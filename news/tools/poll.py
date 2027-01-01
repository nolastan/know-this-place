#!/usr/bin/env python3
"""Poll the news feeds for stories that might name a San Francisco address.

    python3 news/tools/poll.py poll                  # every open feed
    python3 news/tools/poll.py poll --feed sfist     # one of them
    python3 news/tools/poll.py poll --dry-run        # screen, writing nothing at all
    python3 news/tools/poll.py poll --pages 20 --backfill-days 36500   # a new feed's feed
    python3 news/tools/poll.py backfill --since 2026-07-01 --until 2026-07-31
    python3 news/tools/poll.py status                # cursors, at a glance
    python3 news/tools/poll.py screen "a headline"   # why the screen rules the way it does
    python3 news/tools/poll.py audit                 # score the screen against what it queued
    python3 news/tools/poll.py find "1234 Valencia Street"   # does this address have a page?

Stdlib only. This is the mechanical half of [../AGENTS.md](../AGENTS.md): it
fetches each registered feed, works out which items the module has not already
considered, and gives every one of them a verdict — `read`, or `skip` with the
reason. It writes the queue an agent then reads, and advances the cursors.

What it will not do:

  * decide whether a story is worth a page — it only says whether the headline
    and metadata make an address plausible;
  * open an article (that is the reading stage, and it is a judgement call);
  * poll a feed whose `access` is `needs-human` in feeds.json.

The screen is deliberately cheap and deliberately conservative in one
direction: it skips on a clear signal and queues on doubt, because a queued
story costs a glance and a wrongly skipped one is invisible.

`backfill` is the same run over an archive rather than a feed. **An RSS feed is
not an archive** — the open ones carry between one and sixteen days, so a daily
poll sees about two days of news however large `--backfill-days` is set, and
everything an outlet published before the module's first run has never been
looked at. Each feed's `backfill` block in feeds.json names the route into its
archive; the window is bounded to a month, because the crawling is cheap and the
queue it fills is not.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import date, datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent          # news/
REPO = ROOT.parent
FEEDS = ROOT / "feeds.json"
CURSORS = ROOT / "state" / "cursors.json"
QUEUE = ROOT / "queue"
GEOJSON = REPO / "shared" / "addresses.geojson"

UA = {"User-Agent": "know-this-place-news/1.0 (+https://knowthis.place)"}

# How many item ids a cursor remembers. A feed shows 10–30 items, so a few
# hundred is many runs' worth of overlap — enough that an item republished with
# a new date is still recognized, and small enough that the file stays readable.
SEEN_KEPT = 300


# --------------------------------------------------------------------------- #
# Fetching
# --------------------------------------------------------------------------- #

def fetch_landed(url: str, timeout: int = 30, budget: int = 90,
                 tries: int = 3) -> tuple[bytes, str]:
    """(body, the URL it actually landed on). One GET, retried, against a budget.

    urllib's timeout is per-read, so a response that trickles never fires it and
    the run hangs. Read in chunks against a wall clock instead — the same
    caution research/tools/resolve_eas.py takes with DataSF.

    The landing URL is not a detail: the sf-chronicle feed is a Bluesky account
    and every link in it is a bit.ly shortlink, which is not a citation anyone
    can check. urllib followed the redirect all along; this returns where it
    went, so the reader can cite the article's own address.
    """
    for attempt in range(tries):
        try:
            deadline = time.time() + budget
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                landed = r.geturl()
                buf = bytearray()
                while True:
                    if time.time() > deadline:
                        raise TimeoutError(f"response still arriving after {budget}s")
                    chunk = r.read(65536)
                    if not chunk:
                        break
                    buf.extend(chunk)
            return bytes(buf), landed
        except urllib.error.HTTPError as exc:
            # A 404 is an answer, not a transport failure. Retrying one costs
            # 25s of sleeps to be told the same thing three times, and the page
            # walk in fetch_feed() ends on exactly this.
            if exc.code == 404 or attempt == tries - 1:
                raise
        except Exception as exc:  # noqa: BLE001 — any transport error is retryable
            if attempt == tries - 1:
                raise
            wait = (5, 20)[min(attempt, 1)]
            print(f"    retry {attempt + 1}/{tries - 1} in {wait}s: {exc}",
                  file=sys.stderr, flush=True)
            time.sleep(wait)
    return b"", url


def fetch(url: str, timeout: int = 30, budget: int = 90, tries: int = 3) -> bytes:
    """Just the body, for the callers that do not care where it came from."""
    return fetch_landed(url, timeout, budget, tries)[0]


# --------------------------------------------------------------------------- #
# Parsing — three shapes of source
# --------------------------------------------------------------------------- #

def text_of(el) -> str:
    """An element's text with tags stripped and entities already decoded."""
    if el is None:
        return ""
    raw = "".join(el.itertext())
    return " ".join(re.sub(r"<[^>]+>", " ", raw).split())


def when(raw: str) -> str | None:
    """A feed's date string → ISO 8601 UTC, or None if it isn't one.

    Feeds here use RFC 2822 (`Sat, 15 Aug 2026 14:31:28 -0400`), Bluesky drops
    the weekday, and Atom uses ISO. None is a real answer: an item with no date
    is still an item, and the cursor identifies it by id rather than by date.
    """
    raw = (raw or "").strip()
    if not raw:
        return None
    try:
        return parsedate_to_datetime(raw).astimezone(timezone.utc).isoformat()
    except (TypeError, ValueError):
        pass
    try:
        dt = datetime.fromisoformat(raw.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc).isoformat()
    except ValueError:
        return None


def clean_url(url: str) -> str:
    """Drop the campaign parameters a social post hangs off an article link."""
    if not url:
        return url
    parts = urllib.parse.urlsplit(url)
    kept = [(k, v) for k, v in urllib.parse.parse_qsl(parts.query)
            if not k.lower().startswith(("utm_", "ana"))]
    return urllib.parse.urlunsplit(
        (parts.scheme, parts.netloc, parts.path,
         urllib.parse.urlencode(kept), ""))


def parse_rss(body: bytes) -> list[dict]:
    """RSS 2.0 <item>s and Atom <entry>s, in the fields the screen reads."""
    root = ET.fromstring(body)
    out = []
    for el in root.iter():
        tag = el.tag.split("}")[-1]
        if tag not in ("item", "entry"):
            continue
        link = text_of(el.find("{*}link"))
        if not link:  # Atom puts it in an attribute
            href = el.find("{*}link")
            link = href.get("href", "") if href is not None else ""
        summary = (text_of(el.find("{*}description"))
                   or text_of(el.find("{*}summary"))
                   or text_of(el.find("{*}encoded")))
        published = (when(text_of(el.find("{*}pubDate")))
                     or when(text_of(el.find("{*}published")))
                     or when(text_of(el.find("{*}updated"))))
        out.append({
            "id": text_of(el.find("{*}guid")) or link,
            "title": text_of(el.find("{*}title")),
            "url": clean_url(link),
            "published": published,
            "summary": summary[:600],
            "categories": [text_of(c) for c in el.findall("{*}category") if text_of(c)],
            # Some feeds syndicate the whole article. news/tools/read.py uses it
            # when the article page refuses a fetcher — Hoodline's does — but it
            # is never written to disk: it is the outlet's text, not ours.
            "body": text_of(el.find("{*}encoded")),
        })
    return out


POST_LINK = re.compile(r"https?://\S+")


def parse_bluesky(body: bytes) -> list[dict]:
    """A Bluesky account's RSS: posts, not articles.

    There is no <title> element at all — the post text is the whole item — and
    the article it points at is a URL inside that text, frequently a bit.ly.
    So the headline here is the newsroom's own words about the story, and the
    link is the last URL in the post; both are what a reader would follow.
    """
    out = []
    for item in parse_rss(body):
        text = item["summary"] or item["title"]
        links = POST_LINK.findall(text)
        article = clean_url(links[-1].rstrip(".,)")) if links else ""
        headline = POST_LINK.sub("", text).strip(" →—-\n\t ")
        out.append({
            "id": item["id"],
            "title": " ".join(headline.split()),
            "url": article or item["url"],
            "post_url": item["url"],
            "published": item["published"],
            "summary": "",
            "categories": [],
            "link_is_shortened": bool(article) and "bit.ly" in article,
        })
    return out


class Links(HTMLParser):
    """Every <a href> on a page with the text inside it."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.found: list[tuple[str, str]] = []
        self._href = None
        self._text: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self._href = dict(attrs).get("href")
            self._text = []

    def handle_data(self, data):
        if self._href is not None:
            self._text.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self._href is not None:
            self.found.append((self._href, " ".join("".join(self._text).split())))
            self._href, self._text = None, []


# Anchor text that is a button, not a headline. The Westside Observer links
# every story as "More..." and "Read More" and never puts the headline inside
# an <a>; The Infatuation's card link wraps an inline <style>, so its "text"
# opens with a CSS rule.
GENERIC_LINK_TEXT = {"more", "read more", "continue reading", "full story"}


def usable_link_text(text: str) -> bool:
    return bool(text) and "{" not in text and \
        text.lower().strip(" .…»>") not in GENERIC_LINK_TEXT


def html_slug_title(url: str) -> str:
    """slug_title() for a section page's links, which end in .php as often as not.

    The Westside Observer files a story at `/26/12-rogers-gashouse-cove.php`:
    year, then month-dash-slug. Left in, the month reads to the screen as a
    street number ("12 Rogers Gashouse Cove"), so a leading number directly
    after a numeric path segment is dropped.
    """
    path = urllib.parse.urlsplit(url).path
    segs = [p for p in path.split("/") if p]
    title = slug_title(re.sub(r"\.(php|html?|aspx?)$", "", url.split("?")[0]))
    if len(segs) >= 2 and segs[-2].isdigit():
        title = re.sub(r"^\d{1,2} ", "", title)
    return title


def parse_html(body: bytes, feed: dict) -> list[dict]:
    """A section page: the article links on it, in the order they appear.

    No dates and no summaries — a listing page states neither — so an item here
    carries only its headline and its URL, and the cursor is the set of URLs
    already seen rather than a date.

    `max_links` in the feed's row keeps only the first N matching links. A
    homepage that is also the archive — the Westside Observer's lists every
    story back to 2023, 300-odd links — would otherwise outrun the cursor's
    memory (SEEN_KEPT) and hand its oldest stories back as new on every run.
    """
    parser = Links()
    parser.feed(body.decode("utf-8", "replace"))
    pattern = re.compile(feed["link_pattern"])
    texts: dict[str, list[str]] = {}
    order: list[str] = []
    for href, text in parser.found:
        path = urllib.parse.urlsplit(href).path
        if not pattern.match(path):
            continue
        url = clean_url(urllib.parse.urljoin(feed["url"], href))
        if url not in texts:
            texts[url] = []
            order.append(url)
        texts[url].append(text)
    if feed.get("max_links"):
        order = order[:int(feed["max_links"])]
    out = []
    for url in order:
        # A listing links each story twice or three times — the image (empty
        # text), the headline, a "More..." button. Take the first that reads
        # as a headline; failing that, the slug, flagged as the sitemap route
        # flags it, so the reader takes the real headline off the article.
        title = next((t for t in texts[url] if usable_link_text(t)), "")
        item = {"id": url, "title": title, "url": url,
                "published": None, "summary": "", "categories": []}
        if not title:
            item["title"] = html_slug_title(url)
            item["title_from"] = "slug"
        out.append(item)
    return out


PARSERS = {"rss": lambda body, feed: parse_rss(body),
           "bluesky": lambda body, feed: parse_bluesky(body),
           "html": parse_html}


def paged_url(url: str, page: int) -> str:
    """A WordPress feed's page N. Page 1 is the feed's own url, untouched."""
    if page <= 1:
        return url
    parts = urllib.parse.urlsplit(url)
    query = [(k, v) for k, v in urllib.parse.parse_qsl(parts.query) if k != "paged"]
    return urllib.parse.urlunsplit(
        (parts.scheme, parts.netloc, parts.path,
         urllib.parse.urlencode(query + [("paged", str(page))]), parts.fragment))


def fetch_feed(feed: dict, pages: int) -> list[dict]:
    """Every item the feed serves, walking back `pages` pages.

    A feed shows its newest handful and nothing else — SF YIMBY five items, The
    Voice ten — so `--backfill-days` cannot reach a story the feed no longer
    lists, however large it is set. WordPress serves the rest through `?paged=N`,
    and that is the only way back past the front page.

    **The end of the archive arrives as a 404**, and both feeds measured serve
    it as a valid RSS document titled "Page not found" with no items in it. So
    the walk stops on either signal — the 404, or a page that adds no id the
    earlier pages did not already hold — and it stops by *returning what it has*
    rather than raising. Letting the 404 out of here would be a real loss: it
    reaches poll() as a feed-level failure, which discards every page already
    walked and leaves the cursor unmoved. Asking for more pages than a feed has
    is the normal way to backfill one, not an error.

    Paging is an RSS affordance. An html feed is a section page whose paging is
    its own, and a Bluesky feed has none, so both stay at one page.
    """
    if feed["kind"] != "rss":
        pages = 1
    seen: set[str] = set()
    out: list[dict] = []
    for page in range(1, max(1, pages) + 1):
        try:
            body = fetch(paged_url(feed["url"], page))
        except urllib.error.HTTPError as exc:
            if exc.code == 404 and page > 1:
                break       # walked off the end of the archive
            raise           # page 1 is the feed itself; that 404 is a real fault
        fresh = [i for i in PARSERS[feed["kind"]](body, feed) if i["id"] not in seen]
        if not fresh:
            break
        seen.update(i["id"] for i in fresh)
        out.extend(fresh)
        if page < pages:
            time.sleep(2)  # be a polite client
    return out


# --------------------------------------------------------------------------- #
# Backfill — listing candidates an RSS feed can no longer reach
# --------------------------------------------------------------------------- #
#
# **An RSS feed is not an archive.** Measured across the register, an open feed
# carries between one and sixteen days: the daily poll therefore sees roughly
# two days of news however large `--backfill-days` is set, and everything an
# outlet published before the module's first run has never been looked at.
#
# Each route below lists the same kind of candidate item the daily poll lists —
# an id, a title, a url and a date — out of something the outlet publishes for
# crawlers rather than for readers. From there the pipeline is unchanged: the
# same screen, the same queue file, the same rule that an item is considered
# once. A backfill adds a way of *listing*, and no new concepts at all.
#
# The `backfill` block in feeds.json says which route a feed has. A feed with
# no block has no reachable archive — hoodline answers 403 to both its sitemap
# and its article pages, so its feed is the only way in and it stays a
# going-forward source.

BACKFILL_ROUTES = {"paged", "sitemap", "bluesky"}

# A story's date, as the three archives state it.
DATE_IN_PATH = re.compile(r"/(\d{4})/(\d{2})/(\d{2})/")     # /2026/08/31/slug/
MONTH_IN_URL = re.compile(r"(\d{4})-(\d{2})(?!\d)")          # sitemap-2026-08.xml
DAY_IN_URL = re.compile(r"(\d{4})-(\d{2})-(\d{2})")          # ?date=2026-08-14

# Path segments that are not the headline: the date, the opaque CMS id the
# Examiner ends every URL with, and the section names above it.
OPAQUE_SEGMENT = re.compile(r"^(?:article_[0-9a-f-]+\.html|index\.html|\d+)$", re.I)


def slug_title(url: str) -> str:
    """A headline reconstructed from the URL an outlet built out of it.

    A sitemap states a URL and a date and nothing else — no title, no summary,
    no tags. The slug is the only text there is, and it is a real rendering of
    the headline: `/2026/08/31/lurie-moves-overhaul-500m-homelessness-contracts/`
    is what the desk wrote, hyphenated and lowercased.

    **This is screen material only, and it must never reach a page.** The
    module publishes a headline verbatim, and a lowercased slug put back into
    title case is not a headline anyone wrote — `news/AGENTS.md` forbids
    editing one, and this would be editing every word of it. An item listed
    this way carries `title_from: "slug"` so the reading stage knows to take
    the headline off the article itself, which `read.py` already prints.

    Title case rather than the slug as-is because the screen's address patterns
    are written for the way a headline capitalizes: `1234-market-street` only
    reads as an address once it says `1234 Market Street`.
    """
    parts = [p for p in urllib.parse.urlsplit(url).path.split("/") if p]
    parts = [p for p in parts if not OPAQUE_SEGMENT.match(p)]
    if not parts:
        return ""
    words = [w for w in parts[-1].replace(".html", "").split("-") if w]
    return " ".join(w[:1].upper() + w[1:] for w in words)


def parse_sitemap(body: bytes) -> list[tuple[str, str | None]]:
    """(loc, lastmod) for every <url> or <sitemap> in a sitemap document.

    One parser for both halves of the format: an index lists <sitemap> children
    and a leaf lists <url> entries, and both carry <loc> and an optional
    <lastmod>. Which one came back is told by what the locs look like, not by
    the element name, so a route does not have to know in advance.
    """
    root = ET.fromstring(body)
    out = []
    for el in root.iter():
        if el.tag.split("}")[-1] not in ("url", "sitemap"):
            continue
        loc = text_of(el.find("{*}loc"))
        if loc:
            out.append((loc, when(text_of(el.find("{*}lastmod")))))
    return out


def story_date(loc: str, lastmod: str | None) -> str | None:
    """When a sitemap's entry was published, as ISO 8601 UTC.

    **The path wins over `<lastmod>`.** A sitemap's lastmod is when the record
    changed, not when the story ran: sfstandard.com lists a 31 August article
    with a lastmod of 1 September, and every entry in its index carries the
    timestamp of the nightly rebuild. Where the outlet writes the date into the
    URL — `/2026/08/31/slug/` — that is the publication date and it is exact.
    The Examiner writes no date into its paths, and its per-day sitemap's
    lastmod is the publication timestamp, so lastmod is the fallback rather
    than a second-best guess.
    """
    m = DATE_IN_PATH.search(urllib.parse.urlsplit(loc).path)
    if m:
        return f"{m.group(1)}-{m.group(2)}-{m.group(3)}T12:00:00+00:00"
    return lastmod


def child_date(loc: str) -> str | None:
    """The date a child sitemap's own name states — a day, or a month."""
    day = DAY_IN_URL.search(loc)
    if day:
        return day.group(0)
    month = MONTH_IN_URL.search(loc)
    return month.group(0) if month else None


def children_in_window(locs: list[str], since: str, until: str) -> list[str]:
    """The child sitemaps that could hold a story published inside the window.

    Both archives name their children by date — `sitemap-2026-08.xml` a month,
    `editorial.xml?date=2026-08-14` a day — so the window is decided before
    anything is fetched. That is the whole reason to prefer a sitemap route to a
    paged one: a month of the Standard is one request, where reaching the same
    month through `?paged=N` means walking every page published since.

    **An undated child is dropped whenever any child is dated.** The Standard's
    index lists `sitemap-tags`, `sitemap-sections` and `sitemap-pages` beside
    its seventy-one months, and their entries are tag and section listing pages
    carrying a `<lastmod>` of the last time the listing changed — which for a
    busy tag is inside every window. Walked as stories, they put 677 index pages
    into a 294-story month and the screen dutifully queued some of them. Only
    where an index names no dates at all does every child get walked.
    """
    dated = [(loc, child_date(loc)) for loc in locs]
    if any(d for _, d in dated):
        return [loc for loc, d in dated
                if d and (since[:len(d)] <= d <= until[:len(d)])]
    return locs


def sitemap_items(feed: dict, since: str, until: str) -> list[dict]:
    """Every story a sitemap lists inside the window.

    The index may be per-year — the Examiner serves one index of per-day
    sitemaps for each year, and `robots.txt` offers them back to 1900 — so an
    `{year}` in the configured index URL is filled in for each year the window
    touches. The Standard's single index lists every month since 2021-01.
    """
    conf = feed["backfill"]
    years = sorted({since[:4], until[:4]})
    children: list[str] = []
    for year in (years if "{year}" in conf["index"] else [None]):
        url = conf["index"].replace("{year}", year) if year else conf["index"]
        try:
            listed = parse_sitemap(fetch(url))
        except Exception as exc:  # noqa: BLE001 — one missing year is not the run
            print(f"    {url}: {exc}", file=sys.stderr, flush=True)
            continue
        children.extend(children_in_window([loc for loc, _ in listed], since, until))
        time.sleep(2)

    out, seen = [], set()
    for loc in children:
        try:
            entries = parse_sitemap(fetch(loc))
        except Exception as exc:  # noqa: BLE001
            print(f"    {loc}: {exc}", file=sys.stderr, flush=True)
            continue
        for url, lastmod in entries:
            published = story_date(url, lastmod)
            if not published or not (since <= published[:10] <= until):
                continue
            url = clean_url(url)
            if url in seen:
                continue
            seen.add(url)
            out.append({"id": url, "title": slug_title(url), "url": url,
                        "published": published, "summary": "", "categories": [],
                        "title_from": "slug"})
        time.sleep(2)
    return out


def paged_items(feed: dict, since: str, until: str, max_pages: int) -> list[dict]:
    """Every story in the window, walking back through `?paged=N`.

    WordPress serves the rest of a feed's archive this way and it is the only
    route past the front page. The walk is newest-first and the window is in
    the past, so it has to page through everything published since `until`
    before it reaches anything it wants — which is why a sitemap route is
    preferred where an outlet has one.

    It stops on the first of: a page whose newest item is older than `since`,
    the 404 at the end of the archive, a page that adds no id an earlier page
    did not already hold, or `max_pages`. The 404 is the one worth naming:
    both feeds measured serve the end of the archive as a **valid RSS document
    titled "Page not found" with no items in it**, so a walker that trusts the
    parse sees an ordinary empty feed rather than the end.
    """
    out: list[dict] = []
    seen: set[str] = set()
    for page in range(1, max_pages + 1):
        try:
            items = parse_rss(fetch(paged_url(feed["url"], page)))
        except urllib.error.HTTPError as exc:
            if exc.code == 404 and page > 1:
                break
            raise
        fresh = [i for i in items if i["id"] not in seen]
        if not fresh:
            break
        seen.update(i["id"] for i in fresh)
        for item in fresh:
            item.pop("body", None)  # the outlet's article text stays out of the repo
            if item.get("published") and since <= item["published"][:10] <= until:
                out.append(item)
        dated = [i["published"][:10] for i in fresh if i.get("published")]
        if dated and max(dated) < since:
            break               # this page is already older than the window
        time.sleep(2)           # be a polite client
    return out


BSKY_FEED = ("https://public.api.bsky.app/xrpc/app.bsky.feed.getAuthorFeed"
             "?actor={actor}&limit=100&filter=posts_no_replies")


def bluesky_items(feed: dict, since: str, until: str, max_calls: int) -> list[dict]:
    """Every post in the window, walking the account's own API.

    The RSS view of a Bluesky account carries thirty posts and stops.
    `app.bsky.feed.getAuthorFeed` is unauthenticated, serves a hundred at a
    time and pages with a `cursor`, so the whole account is reachable.

    **The ids match the RSS feed's exactly**, which is what makes the two
    routes one cursor: the RSS `<guid>` for a post is its `at://` URI, and that
    is the API's `post.uri`. Without that a backfill would re-queue every post
    the daily poll had already considered, and the cursor could not tell.

    Two things the API gives that the RSS does not, both used here:

    * **the article's real URL.** The post text carries a shortened or
      truncated link — the Chronicle account posts bit.ly — while the embed
      states the destination in full. A citation has to be a link a reader can
      check.
    * **the outlet's own headline and standfirst**, in the link card. That is
      better screen material than a teaser sentence, so it goes in `summary`
      where the screen reads it. The item's `title` stays the post text, as the
      daily route sets it, because that is the newsroom's own words about the
      story and the two routes must screen the same post the same way.

    Reposts are dropped: an account boosting someone else's story is not that
    newsroom reporting on a building.
    """
    actor = feed["backfill"].get("actor") or feed["url"].split("/profile/")[1].split("/")[0]
    out: list[dict] = []
    cursor = ""
    for _ in range(max_calls):
        url = BSKY_FEED.format(actor=urllib.parse.quote(actor))
        if cursor:
            url += "&cursor=" + urllib.parse.quote(cursor)
        page = json.loads(fetch(url))
        posts = page.get("feed") or []
        if not posts:
            break
        oldest = ""
        for entry in posts:
            if entry.get("reason"):
                continue                        # a repost, not their story
            post = entry.get("post") or {}
            record = post.get("record") or {}
            published = when(record.get("createdAt") or post.get("indexedAt") or "")
            if not published:
                continue
            oldest = min(oldest or published, published)
            if not (since <= published[:10] <= until):
                continue
            external = ((post.get("embed") or {}).get("external")
                        or ((record.get("embed") or {}).get("external")) or {})
            link = clean_url(external.get("uri") or "")
            if not link:
                for facet in record.get("facets") or []:
                    for feature in facet.get("features") or []:
                        if feature.get("uri"):
                            link = clean_url(feature["uri"])
            text = " ".join(POST_LINK.sub("", record.get("text") or "").split())
            handle = ((post.get("author") or {}).get("handle") or actor)
            rkey = post.get("uri", "").rsplit("/", 1)[-1]
            out.append({
                "id": post.get("uri") or link,
                "title": text.strip(" →—-"),
                "url": link or f"https://bsky.app/profile/{handle}/post/{rkey}",
                "post_url": f"https://bsky.app/profile/{handle}/post/{rkey}",
                "published": published,
                "summary": " — ".join(p for p in (external.get("title"),
                                                  external.get("description")) if p),
                "categories": [],
            })
        cursor = page.get("cursor") or ""
        if not cursor or (oldest and oldest[:10] < since):
            break
        time.sleep(2)
    return out


def backfill_items(feed: dict, since: str, until: str, max_pages: int) -> list[dict]:
    """The window's candidate items, by whichever route this feed has."""
    route = feed["backfill"]["route"]
    if route == "sitemap":
        return sitemap_items(feed, since, until)
    if route == "paged":
        return paged_items(feed, since, until, max_pages)
    if route == "bluesky":
        return bluesky_items(feed, since, until, max_pages)
    raise ValueError(f"{feed['id']}: unknown backfill route {route!r}")


# --------------------------------------------------------------------------- #
# The screen — is this San Francisco, and might it name an address?
# --------------------------------------------------------------------------- #

# Places that are not San Francisco. Naming one and not naming the city is the
# clearest signal a regional feed gives us.
#
# Richmond is deliberately absent: the Richmond District is San Francisco and
# Richmond is the East Bay, and a headline saying which is rare. Let the other
# signals decide rather than dropping half the Richmond District's coverage.
ELSEWHERE = [
    "oakland", "berkeley", "san jose", "alameda", "emeryville", "san leandro",
    "hayward", "fremont", "union city", "newark", "milpitas", "livermore",
    "dublin", "pleasanton", "danville", "walnut creek", "concord", "martinez",
    "antioch", "richmond, ca", "el cerrito", "albany, ca", "vallejo", "benicia",
    "fairfield", "napa", "sonoma", "santa rosa", "petaluma", "novato",
    "guerneville", "healdsburg", "sebastopol", "san rafael", "marin county",
    "mill valley", "sausalito", "tiburon", "larkspur", "corte madera",
    "daly city", "south san francisco", "brisbane", "pacifica", "colma",
    # The first archive backfill queued a San Ramon planning meeting, because
    # SF YIMBY's "San Francisco metropolitan region" reaches into Contra Costa
    # and the towns it files from were not all here. The headline names the
    # city every time, so listing them is the whole fix.
    "san ramon", "orinda", "lafayette", "moraga", "pleasant hill", "clayton",
    "san pablo", "hercules", "pinole", "rodeo", "oakley", "brentwood, ca",
    "pittsburg", "contra costa", "alameda county", "san mateo county",
    "san bruno", "millbrae", "burlingame", "san mateo", "foster city",
    "redwood city", "menlo park", "palo alto", "mountain view", "sunnyvale",
    "santa clara", "cupertino", "campbell", "saratoga", "los gatos",
    "half moon bay", "east bay", "south bay", "north bay", "peninsula",
    "silicon valley", "sacramento", "san diego", "los angeles", "fresno",
    "stockton", "santa cruz", "monterey", "tahoe", "napa valley",
]

# Phrases that contain "San Francisco" without meaning the city. Stripped before
# the city is looked for, or every Bay Area story reads as an SF story.
NOT_THE_CITY = [
    "south san francisco", "san francisco bay area", "san francisco bay",
    "san francisco 49ers", "san francisco giants", "greater san francisco",
    "san francisco peninsula", "university of san francisco",
    # Another city's neighborhood, wearing a San Francisco neighborhood's name.
    # "San Jose Japantown Boutique Announces Closure" was queued on the first
    # run because Japantown is in the list below and outvoted San Jose.
    "san jose japantown", "oakland chinatown", "oakland's chinatown",
    "west oakland", "east oakland", "north oakland", "downtown oakland",
    "downtown san jose", "downtown berkeley",
]

# Neighborhoods and landmarks that mean San Francisco on their own.
SF_PLACES = [
    "san francisco", "the mission", "mission district", "castro", "tenderloin",
    "soma", "south of market", "bayview", "hunters point", "dogpatch",
    "potrero hill", "bernal heights", "noe valley", "glen park", "excelsior",
    "outer mission", "visitacion valley", "portola", "sunset district",
    "inner sunset", "outer sunset", "richmond district", "inner richmond",
    "outer richmond", "the richmond", "haight", "cole valley", "hayes valley",
    "duboce triangle", "lower haight", "japantown", "fillmore", "western addition",
    "pacific heights", "cow hollow", "marina district", "russian hill",
    "nob hill", "telegraph hill", "north beach", "chinatown", "financial district",
    "union square", "mid-market", "civic center", "twin peaks", "diamond heights",
    "west portal", "st. francis wood", "ingleside", "oceanview", "lakeshore",
    "presidio", "treasure island", "mission bay", "embarcadero", "fisherman's wharf",
    "golden gate park", "the castro", "polk gulch", "russian hill", "sfmta",
    "sfpd", "sfusd", "sf city hall", "board of supervisors",
    "laurel heights", "presidio heights",
]

# Street types as a headline writes them.
STREET_TYPE = (r"(?:Street|St\.|Avenue|Ave\.?|Boulevard|Blvd\.?|Road|Rd\.?|Way|Place|Pl\.?|"
               r"Drive|Dr\.?|Terrace|Lane|Ln\.?|Alley|Court|Ct\.?|Plaza|Row|Steps|Stairway|Circle)")
# A street type may end in a literal full stop, and `\b` after one can never
# match: the dot is not a word character, so a boundary there needs a word
# character next — and "St." is followed by a comma or a space every time. That
# quietly cost every abbreviated address in the corpus. `(?!\w)` is the
# boundary that was meant, and it still refuses "Avenues" and "Wayne".
STREET_TYPE_END = r"(?!\w)"
NUMBERED_ADDRESS = re.compile(
    r"\b(\d{1,5})[A-Za-z]?\s+((?:[A-Z][A-Za-z'\.]+|\d{1,3}(?:st|nd|rd|th))"
    r"(?:\s+[A-Z][A-Za-z'\.]+){0,2})\s+" + STREET_TYPE + STREET_TYPE_END)
NAMED_STREET = re.compile(
    r"\b((?:[A-Z][A-Za-z'\.]+|\d{1,3}(?:st|nd|rd|th))(?:\s+[A-Z][A-Za-z'\.]+){0,1})\s+"
    + STREET_TYPE + STREET_TYPE_END)
STREET_TYPE_NEXT = re.compile(STREET_TYPE + STREET_TYPE_END)

# Story shapes that hang on a building. These are the ones that carry a street
# number in the body even when the headline only names the business.
PLACE_WORDS = [
    "open", "opens", "opening", "reopen", "close", "closes", "closing", "shutter",
    "debut", "launch", "restaurant", "bar", "cafe", "café", "coffee", "bakery",
    "brewery", "taqueria", "diner", "pizzeria", "market", "grocery", "store",
    "shop", "retail", "storefront", "gallery", "museum", "theater", "theatre",
    "venue", "club", "hotel", "motel", "hostel", "building", "tower", "highrise",
    "high-rise", "warehouse", "church", "school", "library", "clinic", "hospital",
    "housing", "apartment", "condo", "unit", "flat", "victorian", "mansion",
    "house", "home", "property", "parcel", "lot", "site", "block", "corner",
    "development", "project", "construction", "renovation", "remodel", "permit",
    "planning commission", "landmark", "historic", "preservation", "demolition",
    "demolish", "fire", "blaze", "collapse", "evict", "eviction", "tenant",
    "landlord", "lease", "leases", "leased", "sold", "sells", "sale", "buys",
    "acquire", "acquisition", "ownership", "listing", "square feet", "sq ft", "sqft",
    "affordable", "shelter", "navigation center", "vacant", "vacancy",
    "restaurant space", "food hall", "mural", "sidewalk", "parklet",
]

# A shape word matches itself and its inflections, and nothing longer. It used
# to match any word that began with it, so "hospitalized" read as a hospital,
# "BART" as a bar and "homelessness" as a home: the first `poll.py audit` found
# those three queueing 36 stories, one of which came to anything.
INFLECTION = r"(?:s|es|d|ed|ing|er|ers)?\b"
PLACE_WORD = {w: re.compile(r"\b" + re.escape(w) + INFLECTION) for w in PLACE_WORDS}

# Story shapes that do not. Only consulted when nothing above matched.
NOT_LOCAL = [
    "weather", "forecast", "storm", "hurricane", "wildfire smoke", "heat wave",
    "earthquake early warning", "49ers", "giants", "warriors", "sharks",
    "valkyries", "super bowl", "playoff", "election", "poll finds", "endorse",
    "ballot measure", "governor", "congress", "senate", "white house", "trump",
    "supreme court", "lawsuit against the state", "recall", "obituary",
    "died at", "opinion", "editorial", "column", "review:", "recipe",
    "things to do", "guide to", "best of", "weekend getaway", "road trip",
    "horoscope", "quiz", "photos:", "video:",
]


def haystack(item: dict) -> str:
    return " ".join([item.get("title") or "", item.get("summary") or "",
                     " ".join(item.get("categories") or [])])


def sf_signal(item: dict, where: str = "all") -> str | None:
    """What says San Francisco about this item, if anything."""
    if where == "all":
        for c in item.get("categories") or []:
            if c.strip().lower() == "san francisco":
                return "tagged San Francisco"
    text = (item.get("title") if where == "title" else haystack(item)).lower()
    for phrase in NOT_THE_CITY:
        text = text.replace(phrase, " ")
    for place in SF_PLACES:
        if re.search(r"\b" + re.escape(place), text):
            return f"names {place}"
    return None


def elsewhere_signal(item: dict, where: str = "all") -> str | None:
    text = (item.get("title") if where == "title" else haystack(item)).lower()
    for place in ELSEWHERE:
        if re.search(r"\b" + re.escape(place) + r"\b", text):
            return place
    return None


# Words a sentence puts between a number and a street name — "1077 on Market
# Street", "40 at Turk Street". They capitalize at the start of a headline and
# read as part of the street name unless they are ruled out here.
CONNECTORS = {"on", "at", "in", "of", "the", "and", "for", "to", "near", "off",
              "from", "by", "with", "a", "an", "is", "was", "as", "its"}


def plausible_street(name: str) -> bool:
    """Is this capture a street name, or a sentence that ran into one?"""
    return not any(w.lower() in CONNECTORS for w in name.split())


# A number and a street with no street type — "400 Divisadero", "2918 Mission".
# The city writes addresses this way constantly and a headline almost always
# does, so the type cannot be required; what stands in for it is the street name
# being one the site already has pages on.
BARE_ADDRESS = re.compile(r"\b(\d{1,5})\s+([A-Z][A-Za-z'\-\.]+)\b")


def inside_a_number(text: str, start: int) -> bool:
    """Is the street number the tail of a bigger figure? "Nearly 86,000
    California children" read as 000 California Street, because the word
    boundary falls after the comma."""
    return bool(re.search(r"\d[,.]$", text[max(0, start - 2):start]))


TABLE = re.compile(r"(?:\b\d+[\d.]*\s+){3,}$")

# San Francisco names its bus lines the way it names its addresses: the 1
# California, the 5 Fulton, the 38 Geary, the 28R 19th Avenue. Nowhere else does
# this trap exist, and it is not academic — a Muni service-change story resolved
# "1 California" onto the page for 1 California Street on the first pass.
TRANSIT = re.compile(r"\b(muni|sfmta|bus|buses|line|lines|route|routes|rapid|owl|"
                     r"streetcar|trolley|shuttle|ridership|headway)\b", re.I)


def looks_like_transit(text: str, start: int, end: int) -> bool:
    """Is this number-and-street a Muni line rather than a building?"""
    return bool(TRANSIT.search(text[max(0, start - 60):start])
                or TRANSIT.search(text[end:end + 60]))


def bare_addresses(text: str, streets: set[str]):
    """(number, street, match) for each untyped address in the text.

    Two traps, both found in real articles on the first pass:

    * **The year.** "2026 Mission Local reported" is not an address on Mission
      Street. A number in the range years occupy counts only when the street
      name ends the phrase — one that runs straight into another capitalized
      word is part of a name.
    * **The table.** A baseball box score in a Chronicle story yielded "291
      Castro" and "239 Hill" out of batting averages, because a column of
      numbers beside a column of surnames looks exactly like a column of
      addresses. A number preceded by a decimal point, or sitting in a run of
      other numbers, is data in a table and not a street number in a sentence.
    """
    for m in BARE_ADDRESS.finditer(text):
        number, name = m.group(1), m.group(2)
        if name.lower() not in streets:
            continue
        before = text[max(0, m.start() - 30):m.start()]
        if inside_a_number(text, m.start()):
            continue
        if before.endswith(".") or before.endswith("-") or TABLE.search(before):
            continue
        if looks_like_transit(text, m.start(), m.end()):
            continue
        rest = text[m.end():m.end() + 40].lstrip()
        continues = bool(re.match(r"[A-Z][a-z]", rest))
        if continues and STREET_TYPE_NEXT.match(rest):
            # The capitalized word it runs into is the street type. "1825
            # Mission St." is an address on a four-digit block, not a year.
            continues = False
        if 1500 <= int(number) <= 2100 and continues:
            continue
        yield number, name, m


def address_signal(item: dict, streets: set[str]) -> tuple[str | None, str]:
    """(how strong, why) — what makes an address plausible in this story.

    `address` is a street number and a street; `street` is a street the site
    already has pages on; `shape` is a story about a building that usually
    carries its address in the body rather than the headline.
    """
    text = haystack(item)
    for m in NUMBERED_ADDRESS.finditer(text):
        if inside_a_number(text, m.start()):
            continue
        if plausible_street(m.group(2)) and not looks_like_transit(text, m.start(), m.end()):
            return "address", f"a street address in the item ({m.group(0)})"
    for number, name, m in bare_addresses(text, streets):
        return "address", f"a street address in the item ({number} {name})"
    for m in NAMED_STREET.finditer(text):
        if m.group(1).lower() in streets:
            return "street", f"names {m.group(0)}, a street the site has pages on"
    lowered = text.lower()
    hit = next((w for w in PLACE_WORDS if PLACE_WORD[w].search(lowered)), None)
    if hit:
        return "shape", f"a story shape that usually carries an address ({hit!r})"
    return None, ""


def screen(item: dict, feed: dict, streets: set[str]) -> tuple[str, str]:
    """(verdict, reason) for one item. `read` queues it; `skip` records why."""
    sf = sf_signal(item)
    other = elsewhere_signal(item)
    kind, why = address_signal(item, streets)

    # The headline is where a story says what it is about. A feed that tags
    # every item "San Francisco" — Hoodline tags a Redwood City fire that way —
    # would otherwise let the tag outvote the headline's own subject.
    other_in_title = elsewhere_signal(item, "title")
    if other_in_title and not sf_signal(item, "title"):
        return "skip", (f"not San Francisco — the headline names {other_in_title} "
                        f"and not the city")
    if not sf and other:
        # A numbered address in a story about Oakland is an Oakland address.
        return "skip", f"not San Francisco — names {other} and not the city"
    if not sf and feed.get("scope") == "bay-area":
        if kind in ("address", "street"):
            # A headline can name the building without naming the city. A named
            # street is thin evidence on its own — plenty of street names are
            # shared across the region — so this queues the story for a reader
            # to confirm the city rather than deciding it here.
            return "read", f"{why}; the city is not named — confirm it is San Francisco"
        return "skip", "no San Francisco signal, and this feed covers the whole region"

    lowered = haystack(item).lower()
    topic = next((w for w in NOT_LOCAL if w in lowered), None)
    if kind in ("address", "street"):
        return "read", why
    if topic:
        # A ballgame at Oracle Park matches 'home' and a restaurant review
        # matches 'restaurant'. Where the only address signal is the shape of
        # the story, a subject that never carries a street number outranks it.
        return "skip", f"unlikely to name an address ({topic!r})"
    if kind:
        return "read", why
    return "skip", "nothing in the headline or metadata points at a building"


# --------------------------------------------------------------------------- #
# The site's own addresses — the street vocabulary, and the page lookup
# --------------------------------------------------------------------------- #

def page_index() -> dict[str, str]:
    """Every published address → its path, from the map's own index.

    A parcel spanning several street numbers is titled as a range — "75–85 West
    Portal Avenue" — and an article prints one number out of it, so the range
    alone answers no lookup an article can make. Each endpoint is registered
    against the same page as well. Endpoints only: the numbers between them are
    not all real, and claiming them would put a story on a building that does
    not exist. The real title still wins where the two collide.

    This is not cosmetic. Some streets are published entirely as ranges, so
    before the endpoints were registered they contributed no name at all to
    `street_vocabulary` below — the screen read a story about Cole Street as a
    story about a street the site has never heard of.

    The index is a build artefact and gitignored, so a fresh clone — every
    scheduled run, every cloud session — has none. Returning nothing then
    screened the whole poll against an empty street vocabulary and had
    `read.py` report every address "(no page)", the Transamerica Pyramid
    included, without a word of warning. It is built here instead: the map
    index alone takes about three seconds and writes what `build_site.py`
    would.
    """
    if not GEOJSON.exists():
        import subprocess
        print(f"{GEOJSON.relative_to(REPO)} is missing — building it "
              "(scripts/build_map_index.py)", file=sys.stderr)
        subprocess.run([sys.executable, str(REPO / "scripts" / "build_map_index.py")],
                       check=False, stdout=subprocess.DEVNULL)
    if not GEOJSON.exists():
        sys.exit(f"{GEOJSON.relative_to(REPO)} could not be built; run "
                 "`python3 scripts/build_site.py` before screening or reading")
    data = json.loads(GEOJSON.read_text(encoding="utf-8"))
    titles, endpoints = {}, {}
    for f in data.get("features", []):
        props = f.get("properties")
        if not props:
            continue
        # A named building is titled by its name ("Transamerica Pyramid") and
        # carries its street address in `s`; reading `t` alone made every
        # named building — the ones the news writes about — look page-less.
        for title in {props["t"].lower(), (props.get("s") or "").lower()} - {""}:
            if not re.match(r"^\d", title):
                titles.setdefault(title, props["p"])
                continue
            titles[title] = props["p"]
            m = re.match(r"^(\d+[a-z]?)[\u2013-](\d+[a-z]?)\s+(.*)$", title)
            if m:
                for number in (m.group(1), m.group(2)):
                    endpoints.setdefault(f"{number} {m.group(3)}", props["p"])
    return {**endpoints, **titles}


def street_vocabulary(pages: dict[str, str]) -> set[str]:
    """The street names the site has pages on, as a headline would write them."""
    out = set()
    for addr in pages:
        m = re.match(r"^\d+[a-z]?\s+(.*)$", addr)
        if not m:
            continue
        name = re.sub(r"\s+(street|avenue|boulevard|road|way|place|drive|terrace|lane|"
                      r"alley|court|plaza|row|steps|stairway|circle|park|path|walk)$",
                      "", m.group(1))
        if name:
            out.add(name)
    return out


# --------------------------------------------------------------------------- #
# Cursors
# --------------------------------------------------------------------------- #

def load_cursors() -> dict:
    if CURSORS.exists():
        return json.loads(CURSORS.read_text(encoding="utf-8"))
    return {"$comment": "One cursor per feed: what news/tools/poll.py has already "
                        "considered. See news/AGENTS.md.", "feeds": {}}


def save_cursors(cursors: dict) -> None:
    CURSORS.parent.mkdir(parents=True, exist_ok=True)
    CURSORS.write_text(json.dumps(cursors, indent=2, ensure_ascii=False) + "\n",
                       encoding="utf-8")


def is_new(item: dict, cursor: dict, floor: str | None) -> bool:
    """Has this item been considered before?

    Identity is the item's id — a feed re-dates a story it edits, and a date
    alone would hand it back every run. The date is only a floor: on the first
    run of a feed it stops the whole backfill landing in one queue.
    """
    if item["id"] in set(cursor.get("seen") or []):
        return False
    published = item.get("published")
    if floor and published and published < floor:
        return False
    return True


# --------------------------------------------------------------------------- #
# The run
# --------------------------------------------------------------------------- #

def poll(feed_ids: list[str], backfill_days: int, dry_run: bool,
         queue_all: bool, pages: int = 1) -> int:
    register = json.loads(FEEDS.read_text(encoding="utf-8"))["feeds"]
    cursors = load_cursors()
    # Not `pages` — that is the archive depth to walk, and shadowing it here
    # handed fetch_feed a dict, which failed every rss feed in the register.
    site_pages = page_index()
    streets = {s.lower() for s in street_vocabulary(site_pages)}
    today = date.today().isoformat()
    floor_default = (datetime.now(timezone.utc)
                     - timedelta(days=backfill_days)).isoformat()

    polled, queued, skipped = [], [], []
    for feed in register:
        if feed_ids and feed["id"] not in feed_ids:
            continue
        if feed.get("access") != "open" and not feed_ids:
            polled.append({"feed": feed["id"], "skipped_feed": feed.get("access"),
                           "note": "not polled — see feeds.json"})
            print(f"{feed['id']}: not polled ({feed.get('access')})", flush=True)
            continue
        if feed.get("access") != "open":
            print(f"{feed['id']}: feeds.json marks this {feed.get('access')!r}; "
                  f"polling it is a decision for a human, not a flag. Skipped.",
                  file=sys.stderr, flush=True)
            continue

        cursor = cursors.setdefault("feeds", {}).setdefault(feed["id"], {})
        try:
            items = fetch_feed(feed, pages)
        except Exception as exc:  # noqa: BLE001 — one bad feed must not end the run
            polled.append({"feed": feed["id"], "error": str(exc)})
            print(f"{feed['id']}: FAILED — {exc}", file=sys.stderr, flush=True)
            continue

        # A feed with no cursor yet is being read for the first time; without a
        # floor its whole backfill would land in one queue.
        floor = None if cursor.get("seen") else floor_default
        fresh = [i for i in items if is_new(i, cursor, floor)]
        for item in fresh:
            verdict, reason = ("read", "queued by --all") if queue_all else \
                screen(item, feed, streets)
            row = dict(item, feed=feed["id"], outlet=feed["outlet"],
                       verdict=verdict, reason=reason)
            row.pop("body", None)   # the outlet's article text stays out of the repo
            (queued if verdict == "read" else skipped).append(row)

        n_read = sum(1 for i in queued if i["feed"] == feed["id"])
        polled.append({"feed": feed["id"], "fetched": len(items),
                       "considered": len(fresh), "queued": n_read,
                       "skipped": len(fresh) - n_read})
        print(f"{feed['id']}: {len(items)} in the feed, {len(fresh)} new, "
              f"{n_read} queued to read", flush=True)

        if not dry_run:
            seen = list(dict.fromkeys([i["id"] for i in items]
                                      + list(cursor.get("seen") or [])))[:SEEN_KEPT]
            dates = [i["published"] for i in items if i.get("published")]
            cursor.update({
                "url": feed["url"],
                "last_run": today,
                "latest_published": max(dates) if dates else cursor.get("latest_published"),
                "considered": (cursor.get("considered") or 0) + len(fresh),
                "queued": (cursor.get("queued") or 0) + n_read,
                "seen": seen,
            })
        time.sleep(2)  # be a polite client

    run = {"run": today, "polled": polled, "items": queued, "skipped": [
        {k: s[k] for k in ("feed", "title", "url", "reason") if k in s} for s in skipped]}
    if not (queued or skipped):
        print("\nNothing new.")
    elif dry_run:
        # A dry run writes no queue file. The queue is the durable worklist and
        # the cursor is not, so one written here would list items screened
        # against cursors that never moved — work the next real run would do
        # again, from a file claiming it had already been done. Worse where a
        # real queue exists: the append path below would mix these items into a
        # worklist someone is part-way through draining.
        print(f"\n{len(queued)} to read, {len(run['skipped'])} skipped "
              f"(--dry-run: no queue file written)")
    else:
        QUEUE.mkdir(parents=True, exist_ok=True)
        path = QUEUE / f"{today}.json"
        if path.exists():  # a second run the same day appends rather than clobbers
            prev = json.loads(path.read_text(encoding="utf-8"))
            have = {i["url"] for i in prev.get("items", [])}
            run["items"] = prev.get("items", []) + [i for i in queued if i["url"] not in have]
            run["skipped"] = prev.get("skipped", []) + run["skipped"]
            run["polled"] = prev.get("polled", []) + run["polled"]
        path.write_text(json.dumps(run, indent=2, ensure_ascii=False) + "\n",
                        encoding="utf-8")
        print(f"\n{len(run['items'])} to read, {len(run['skipped'])} skipped "
              f"→ {path.relative_to(REPO)}")

    if not dry_run:
        save_cursors(cursors)
    else:
        print("(--dry-run: cursors not moved, no queue file written)")
    return 0


# A month is the batch unit, and it is a rule rather than advice. The cost is
# not the crawling — a full walk of two paged archives is about fifty minutes of
# polite requests, which is fine — it is the queue: at the screen rates measured
# on the register, a year of the whole set would put several thousand articles
# into one file, and stage 2 fetches and judges every one of them. That is far
# past what a reading pass can drain, and news/AGENTS.md makes the queue durable
# state somebody then has to deal with. Pick a window, drain it, go again.
BACKFILL_MAX_DAYS = 31


def already_written(feed_id: str) -> set[str]:
    """Every article url this feed has already recorded a verdict on.

    The items files are the module's long memory: a story that was read and
    published, and a story that was read and declined, are both in there. The
    cursor's `seen` ring is only a few hundred ids deep, so on a window that
    overlaps the daily poll's coverage this is what stops a story being handed
    to a reader twice.
    """
    out: set[str] = set()
    for path in sorted((ROOT / "items" / feed_id).glob("*.json")):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for finding in data.get("findings") or []:
            url = ((finding.get("citation") or {}).get("url") or "")
            if url:
                out.add(clean_url(url))
    return out


def covered_window(published: str | None, cursor: dict) -> str | None:
    """The recorded backfill window this item's date falls in, if any.

    **A backfill's memory is the window, not a list of ids.** The daily poll
    remembers a few hundred ids because a feed re-dates a story it edits and
    hands it back; an archive does not — a sitemap or a paged walk states the
    publication date, and a window that has been walked has been walked. Keeping
    ids instead would mean either an unbounded list in the cursor, or the
    backfill's thousands of ids evicting the daily poll's few hundred from the
    ring and making every recent story new again.

    What this trades away is a story added to an archive after its window was
    walked. That is rare enough to accept and cheap to fix: re-run the window
    with `--force`.
    """
    if not published:
        return None
    for window in ((cursor.get("backfill") or {}).get("windows") or []):
        if window["from"] <= published[:10] <= window["to"]:
            return f"{window['from']}..{window['to']}"
    return None


def backfill(feed_ids: list[str], since: str, until: str, dry_run: bool,
             queue_all: bool, max_pages: int, force: bool) -> int:
    """Screen one window of an outlet's archive, exactly as the daily poll does.

    The only new thing here is the listing. Everything after it — the screen,
    the queue file, the verdict on every item, the rule that an item is
    considered once — is the daily pipeline unchanged.
    """
    for stamp in (since, until):
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", stamp):
            print(f"--since and --until are dates: {stamp!r} is not one", file=sys.stderr)
            return 2
    if until < since:
        print(f"the window runs backwards: {since} to {until}", file=sys.stderr)
        return 2
    span = (date.fromisoformat(until) - date.fromisoformat(since)).days + 1
    if span > BACKFILL_MAX_DAYS and not force:
        print(f"{since} to {until} is {span} days. The batch unit is a month "
              f"({BACKFILL_MAX_DAYS} days): a wider window fills a queue file past "
              f"what a reading pass can drain, and the queue is durable state. "
              f"Narrow it, or pass --force and say why in the PR.", file=sys.stderr)
        return 2

    waiting = [p for p in sorted(QUEUE.glob("backfill-*.json"))
               if json.loads(p.read_text(encoding="utf-8")).get("items")]
    if waiting and not force:
        print("a backfill queue is still waiting to be read:", file=sys.stderr)
        for p in waiting:
            print(f"  {p.relative_to(REPO)}", file=sys.stderr)
        print("Drain it before listing another window — that is the batching rule, "
              "not a lock. --force overrides.", file=sys.stderr)
        return 2

    register = json.loads(FEEDS.read_text(encoding="utf-8"))["feeds"]
    cursors = load_cursors()
    site_pages = page_index()
    streets = {s.lower() for s in street_vocabulary(site_pages)}
    today = date.today().isoformat()

    polled, queued, skipped = [], [], []
    for feed in register:
        if feed_ids and feed["id"] not in feed_ids:
            continue
        if not feed.get("backfill"):
            if feed_ids:
                print(f"{feed['id']}: no backfill block in feeds.json — this outlet "
                      f"has no reachable archive, or nobody has found it yet.",
                      file=sys.stderr, flush=True)
            continue
        if feed.get("access") != "open":
            print(f"{feed['id']}: not polled ({feed.get('access')})", flush=True)
            polled.append({"feed": feed["id"], "skipped_feed": feed.get("access")})
            continue

        cursor = cursors.setdefault("feeds", {}).setdefault(feed["id"], {})
        print(f"{feed['id']}: walking the {feed['backfill']['route']} route "
              f"for {since}..{until}", flush=True)
        try:
            items = backfill_items(feed, since, until, max_pages)
        except Exception as exc:  # noqa: BLE001 — one bad archive must not end the run
            polled.append({"feed": feed["id"], "route": feed["backfill"]["route"],
                           "window": [since, until], "error": str(exc)})
            print(f"{feed['id']}: FAILED — {exc}", file=sys.stderr, flush=True)
            continue

        written = already_written(feed["id"])
        seen_ids = set(cursor.get("seen") or [])
        fresh, repeats = [], {"cursor": 0, "items_file": 0, "window": 0}
        for item in items:
            if item["id"] in seen_ids:
                repeats["cursor"] += 1
            elif clean_url(item["url"]) in written:
                repeats["items_file"] += 1
            elif covered_window(item.get("published"), cursor):
                repeats["window"] += 1
            else:
                fresh.append(item)

        for item in fresh:
            verdict, reason = ("read", "queued by --all") if queue_all else \
                screen(item, feed, streets)
            row = dict(item, feed=feed["id"], outlet=feed["outlet"],
                       verdict=verdict, reason=reason, listed_by="backfill")
            row.pop("body", None)
            (queued if verdict == "read" else skipped).append(row)

        n_read = sum(1 for i in queued if i["feed"] == feed["id"])
        polled.append({"feed": feed["id"], "route": feed["backfill"]["route"],
                       "window": [since, until], "listed": len(items),
                       "already_considered": repeats, "considered": len(fresh),
                       "queued": n_read, "skipped": len(fresh) - n_read})
        print(f"{feed['id']}: {len(items)} in the window, "
              f"{sum(repeats.values())} already considered, {len(fresh)} new, "
              f"{n_read} queued to read", flush=True)

        if not dry_run:
            windows = (cursor.setdefault("backfill", {})
                             .setdefault("windows", []))
            windows[:] = [w for w in windows
                          if not (w["from"] == since and w["to"] == until)]
            windows.append({"from": since, "to": until, "run": today,
                            "route": feed["backfill"]["route"],
                            "listed": len(items), "considered": len(fresh),
                            "queued": n_read})
            windows.sort(key=lambda w: (w["from"], w["to"]))
        time.sleep(2)

    run = {"run": today, "backfill": {"since": since, "until": until},
           "polled": polled, "items": queued,
           "skipped": [{k: s[k] for k in ("feed", "title", "url", "reason")
                        if k in s} for s in skipped]}
    if not (queued or skipped):
        print("\nNothing new in the window.")
    elif dry_run:
        print(f"\n{len(queued)} to read, {len(run['skipped'])} skipped "
              f"(--dry-run: no queue file written, no window recorded)")
    else:
        QUEUE.mkdir(parents=True, exist_ok=True)
        path = QUEUE / f"backfill-{since}-to-{until}.json"
        if path.exists():
            prev = json.loads(path.read_text(encoding="utf-8"))
            have = {i["url"] for i in prev.get("items", [])}
            run["items"] = prev.get("items", []) + [i for i in queued
                                                    if i["url"] not in have]
            run["skipped"] = prev.get("skipped", []) + run["skipped"]
            run["polled"] = prev.get("polled", []) + run["polled"]
        path.write_text(json.dumps(run, indent=2, ensure_ascii=False) + "\n",
                        encoding="utf-8")
        print(f"\n{len(run['items'])} to read, {len(run['skipped'])} skipped "
              f"→ {path.relative_to(REPO)}")

    if dry_run:
        print("(--dry-run: no window recorded)")
    else:
        save_cursors(cursors)
    return 0


def status() -> int:
    register = {f["id"]: f for f in json.loads(FEEDS.read_text(encoding="utf-8"))["feeds"]}
    cursors = load_cursors().get("feeds", {})
    head = f"{'feed':<22}{'last run':<12}{'newest item':<28}{'considered':>11}{'queued':>8}"
    print(head)
    print("-" * len(head))
    for fid, feed in register.items():
        c = cursors.get(fid, {})
        newest = (c.get("latest_published") or "")[:19].replace("T", " ")
        note = "" if feed.get("access") == "open" else f"   ({feed.get('access')})"
        print(f"{fid:<22}{c.get('last_run', '—'):<12}{newest or '—':<28}"
              f"{c.get('considered', 0):>11}{c.get('queued', 0):>8}{note}")
    walked = [(fid, w) for fid, c in cursors.items()
              for w in ((c.get("backfill") or {}).get("windows") or [])]
    if walked:
        print(f"\n{len(walked)} archive window(s) walked:")
        for fid, w in sorted(walked, key=lambda r: (r[1]["from"], r[0])):
            print(f"  {fid:<22}{w['from']}..{w['to']}  {w['route']:<9}"
                  f"{w['listed']:>5} listed, {w['queued']} queued")
    no_route = [fid for fid, f in register.items()
                if f.get("access") == "open" and not f.get("backfill")]
    if no_route:
        print(f"\nno archive route: {', '.join(no_route)} "
              f"(going-forward sources — see feeds.json)")
    pending = sorted(QUEUE.glob("*.json"))
    if pending:
        total = sum(len(json.loads(p.read_text(encoding='utf-8')).get("items", []))
                    for p in pending)
        print(f"\n{len(pending)} queue file(s) waiting to be read, {total} item(s):")
        for p in pending:
            print(f"  {p.relative_to(REPO)}")
    return 0


def explain(headline: str) -> int:
    """Run the screen over one headline and say what it saw. Tuning aid."""
    pages = page_index()
    streets = {s.lower() for s in street_vocabulary(pages)}
    item = {"title": headline, "summary": "", "categories": []}
    for scope in ("sf", "bay-area"):
        verdict, reason = screen(item, {"scope": scope}, streets)
        print(f"  scope={scope:<9} {verdict:<5} — {reason}")
    kind, why = address_signal(item, streets)
    print(f"\n  San Francisco signal: {sf_signal(item) or '—'}")
    print(f"  elsewhere signal:     {elsewhere_signal(item) or '—'}")
    print(f"  address signal:       {f'{kind} — {why}' if kind else '—'}")
    return 0


def queued_history() -> list[dict]:
    """Every item a drained queue file ever held, newest copy of each.

    Queue files are deleted once read, so the record of what the screen let
    through lives in git history — on every branch, since a run's queue is
    committed on its `news/` branch. An item still sitting in a queue file
    has no outcome yet and is left out.
    """
    import subprocess

    def git(*args: str) -> str:
        return subprocess.run(["git", "-C", str(REPO), *args],
                              capture_output=True, text=True).stdout

    waiting = set()
    for p in QUEUE.glob("*.json"):
        waiting |= {i["url"] for i in json.loads(p.read_text(encoding="utf-8")).get("items", [])}
    seen: dict[str, dict] = {}
    for commit in git("log", "--all", "--format=%H", "--", "news/queue/").split():
        for name in git("ls-tree", "-r", "--name-only", commit, "news/queue/").split():
            if not name.endswith(".json"):
                continue
            try:
                items = json.loads(git("show", f"{commit}:{name}")).get("items", [])
            except ValueError:
                continue
            for i in items:
                if i.get("url") and i["url"] not in waiting:
                    seen.setdefault(i["url"], i)
    return list(seen.values())


def outcomes() -> dict[str, str]:
    """url → `published` or `found`, from the items files; absent means read
    and nothing written."""
    out: dict[str, str] = {}
    for f in (ROOT / "items").glob("*/*.json"):
        for x in json.loads(f.read_text(encoding="utf-8")).get("findings", []):
            url = (x.get("citation") or {}).get("url")
            if not url:
                continue
            status = (x.get("publish") or {}).get("status")
            if status == "published" or out.get(url) != "published":
                out[url] = "published" if status == "published" else "found"
    return out


def trigger(verdict: str, reason: str) -> str:
    """The rule behind a verdict, as one short key to count by."""
    if verdict == "skip":
        return "skip"
    m = re.search(r"usually carries an address \('([^']+)'\)", reason)
    if m:
        return f"shape: {m.group(1)}"
    if "confirm it is San Francisco" in reason:
        return "address, city unconfirmed"
    if reason.startswith("a street address"):
        return "street address"
    if reason.startswith("names "):
        return "named street"
    return reason[:40]


def audit(top: int) -> int:
    """Score the current screen against what became of every story it queued.

    Every drained queue item has an outcome: Claude published it, wrote a
    finding and declined it, or read it and wrote nothing. Replaying today's
    screen over them says which rules queue stories that never come to
    anything — the ones to tune — and whether a change to the screen would
    now skip a story that was published. That last is a regression, and the
    command fails on it. Skipped items are not replayed: the queue files keep
    only their titles, and the screen read more than that.
    """
    register = {f["id"]: f for f in json.loads(FEEDS.read_text(encoding="utf-8"))["feeds"]}
    streets = {s.lower() for s in street_vocabulary(page_index())}
    fate = outcomes()
    rows = []
    for i in queued_history():
        item = {"title": i.get("title"), "summary": i.get("summary"),
                "categories": i.get("categories") or []}
        verdict, reason = screen(item, register.get(i["feed"], {}), streets)
        rows.append({"item": i, "now": verdict, "why": reason,
                     "rule": trigger(verdict, reason), "fate": fate.get(i["url"], "nothing")})
    if not rows:
        print("no drained queue files in git history")
        return 0

    def table(key: str, title: str) -> None:
        groups: dict[str, list[dict]] = {}
        for r in rows:
            groups.setdefault(r[key] if key != "feed" else r["item"]["feed"], []).append(r)
        print(f"{title:<30}{'queued':>7}{'found':>7}{'published':>10}{'nothing':>9}")
        for k, rs in sorted(groups.items(), key=lambda kv: -len(kv[1]))[:top]:
            n = {f: sum(r["fate"] == f for r in rs) for f in ("found", "published", "nothing")}
            print(f"{k:<30}{len(rs):>7}{n['found'] + n['published']:>7}"
                  f"{n['published']:>10}{n['nothing']:>9}")
        print()

    print(f"{len(rows)} queued stories with an outcome, replayed through today's screen\n")
    table("feed", "by feed")
    table("rule", "by the rule that queues it now")
    dropped = [r for r in rows if r["now"] == "skip"]
    lost = [r for r in dropped if r["fate"] == "published"]
    found = [r for r in dropped if r["fate"] == "found"]
    print(f"today's screen would skip {len(dropped)} of them: "
          f"{len(lost)} published, {len(found)} found and declined, "
          f"{len(dropped) - len(lost) - len(found)} that came to nothing")
    for label, rs in (("PUBLISHED — the screen must not skip these", lost),
                      ("found, then declined", found)):
        if rs:
            print(f"\n  {label}:")
            for r in rs:
                print(f"    {r['item']['feed']:<16} {(r['item'].get('title') or '')[:80]}\n"
                      f"    {'':<16} → {r['why']}")
    return 1 if lost else 0


def find(address: str) -> int:
    """Does the site have a page for this address? The reader's first question."""
    pages = page_index()
    key = " ".join(address.lower().split())
    hit = pages.get(key)
    if hit:
        print(f"{address} → {hit}")
        return 0
    m = re.match(r"^(\d+[a-z]?)\s+(.*)$", key)
    if m:
        near = sorted(p for a, p in pages.items()
                      if a.endswith(" " + m.group(2)))[:8]
        if near:
            print(f"No page for {address}. The site has {len(near)} page(s) on that "
                  f"street, e.g.:")
            for p in near:
                print(f"  {p}")
            return 1
    print(f"No page for {address}, and none on that street. "
          f"research/tools/resolve_eas.py decides whether one should exist.")
    return 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="command", required=True)

    p = sub.add_parser("poll", help="fetch every open feed and screen what's new")
    p.add_argument("--feed", action="append", default=[], help="only this feed id")
    p.add_argument("--backfill-days", type=int, default=14,
                   help="on a feed's first run, ignore items older than this (default 14)")
    p.add_argument("--dry-run", action="store_true",
                   help="screen without moving cursors or writing a queue file")
    p.add_argument("--all", action="store_true", dest="queue_all",
                   help="queue every new item, screening nothing out")
    p.add_argument("--pages", type=int, default=1,
                   help="walk this many pages back through an rss feed's archive "
                        "(default 1; the feed's own page). Pair with a large "
                        "--backfill-days to backfill a newly registered feed.")

    p = sub.add_parser("backfill", help="screen one window of an archive the feed "
                                       "can no longer reach")
    p.add_argument("--since", required=True, metavar="YYYY-MM-DD",
                   help="the oldest publication date to consider")
    p.add_argument("--until", required=True, metavar="YYYY-MM-DD",
                   help="the newest publication date to consider")
    p.add_argument("--feed", action="append", default=[], help="only this feed id")
    p.add_argument("--dry-run", action="store_true",
                   help="screen without recording the window or writing a queue file")
    p.add_argument("--all", action="store_true", dest="queue_all",
                   help="queue every new item, screening nothing out")
    p.add_argument("--max-pages", type=int, default=400,
                   help="guard on the paged and bluesky walks (default 400)")
    p.add_argument("--force", action="store_true",
                   help="allow a window wider than a month, a window already "
                        "recorded, and a run while a backfill queue is waiting")

    sub.add_parser("status", help="what each cursor knows")

    p = sub.add_parser("screen", help="explain the screen's verdict on a headline")
    p.add_argument("headline")

    p = sub.add_parser("audit", help="replay today's screen over every story it ever "
                                     "queued, against what became of each")
    p.add_argument("--top", type=int, default=25, help="rows per table (default 25)")

    p = sub.add_parser("find", help="the page path for an address, if the site has one")
    p.add_argument("address")

    args = ap.parse_args()
    if args.command == "poll":
        return poll(args.feed, args.backfill_days, args.dry_run,
                    args.queue_all, args.pages)
    if args.command == "backfill":
        return backfill(args.feed, args.since, args.until, args.dry_run,
                        args.queue_all, args.max_pages, args.force)
    if args.command == "status":
        return status()
    if args.command == "screen":
        return explain(args.headline)
    if args.command == "audit":
        return audit(args.top)
    return find(args.address)


if __name__ == "__main__":
    sys.exit(main())
