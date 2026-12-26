# The news pipeline — the working detail

[AGENTS.md](AGENTS.md) is the rules core: what the module is for, what an entry
is, and the privacy limits. This file is the mechanics of each stage — read the
section for the stage you are on, not the file.

| Stage | section |
|---|---|
| poll | [Cursors](#cursors-what-already-considered-means) · [The screen](#the-screen) · [Backfill](#backfill-the-archive-behind-the-feed) |
| read | [Reading an article](#reading-an-article) |
| extract | [Items files](#items-files) |
| publish | [The entry and its markup](#the-entry-and-its-markup) · [Rules that catch publishers out](#rules-that-catch-publishers-out) · [The homepage grid](#the-homepage-grid) |
| all of it, unattended | [Running it unattended](#running-it-unattended) |

---

## Cursors: what "already considered" means

Every feed has a cursor in [state/cursors.json](state/cursors.json), and the
rule it encodes is the module's memory:

> **An item is considered once. Considered means a verdict was recorded — read
> *or* skipped — not that anything was published.**

- **Identity is the item's id**, not its date. Feeds re-date stories they edit,
  and a date cursor hands the same story back every run.
- **A cursor remembers the last few hundred ids** it has seen. A feed shows ten
  to thirty items, so that is many runs of overlap.
- **A feed's first run has no cursor**, so it takes only the last two weeks
  (`--backfill-days`). Without that, a first run queues a feed's whole backfill.
- **A failed fetch does not move a cursor.** One dead feed must not silently
  swallow a day of another's stories, and the run reports it.
- **Cursors move on a skip.** That is the point of recording the reason: a skip
  is a decision the module stands behind, not an item it never got to.

`poll.py status` prints where every cursor stands.

**The queue file is the durable worklist, and the cursor is not.** Polling
advances the cursor for everything it screened, so a story only survives in
`queue/<date>.json` — delete that file when it has been drained, and leave it
alone when it hasn't. An unfinished queue is picked up by the next pass;
`poll.py status` lists every queue file still waiting. This is the one place
where deleting a file is the right way to record that work is done.

**A cursor is only true on the branch it was advanced on.** Nothing this module
produces reaches `main` without a human merging it, which means the cursors,
the queue and the items files live on a branch until then — and a run that
started from `main` while a previous run's PR sat unmerged would re-fetch,
re-screen and re-read everything that PR had already considered. So the daily
workflow looks for an open PR whose branch begins `news/` and **continues on
that branch**, merging `main` in to stay current. One PR accumulates until a
human merges it; only then does the next run start fresh.

That is why the workflow commits *every* run, including a run that found
nothing publishable. An empty-handed run still advanced the cursors, and if it
pushes nothing, the next run does its work again.

The cost of the alternative is worth knowing, because it is not just wasted
tokens: the feeds carry between one and five days. A PR left unmerged for a
week, with the cursors stranded on it, would let the stories it had queued age
out of the feeds entirely — lost rather than merely repeated.

## The screen

`poll.py` gives every new item a verdict from its headline, summary and tags
alone. It is cheap, it is wrong sometimes, and it is **deliberately asymmetric**:
it skips only on a clear signal and queues on doubt, because a queued story
costs a glance and a wrongly skipped one is invisible forever.

**San Francisco only.** Most of these outlets cover the whole Bay Area, and half
their stories are about somewhere else.

- The **headline** decides the geography. A feed that tags every item "San
  Francisco" — Hoodline tags a Redwood City arrest that way — must not let its
  tag outvote the headline's own subject.
- **"South San Francisco" is a different city**, and so are "San Francisco Bay
  Area", "the San Francisco Peninsula" and the Giants. Strip those before
  looking for the city.
- **Richmond is not in the elsewhere list.** The Richmond District is San
  Francisco and Richmond is the East Bay; dropping every "Richmond" would cost
  a whole district's coverage. Let the other signals decide.
- **A page's title may be a range, and a story never prints one.** `page_index`
  reads the map's index, where a parcel spanning numbers is titled "75–85 West
  Portal Avenue" — so a lookup for the number an article actually prints, 85,
  used to find nothing. Both endpoints are now registered against the page as
  well (endpoints only: the numbers between them are not all real addresses).
  This fed the screen too, through `street_vocabulary`: 48 street names reached
  it from nowhere else, because every page on those streets is a ranged address,
  so the screen had been reading stories about Cole, Clipper and Davis Streets
  as stories about streets the site does not cover.
- **A named building is titled by its name, not its address.** The map's index
  carries "Transamerica Pyramid" in `t` and "600 Montgomery Street" in `s`;
  `page_index` read only `t`, so every named building — the buildings the news
  writes about most — looked page-less, and 15 street names reached the screen
  from nowhere else. Both are registered now.
- **The map's index is a build artefact, and a fresh clone has none.** Every
  scheduled run and every cloud session starts without
  `shared/addresses.geojson`; `page_index` used to return nothing then, so the
  poll screened against an empty street vocabulary and `read.py` called every
  address "(no page)" without a word. It now builds the index itself
  (`scripts/build_map_index.py`, about three seconds) and stops if it cannot.
- A story on a **bay-area** feed that names an address but not the city is
  queued anyway, with the doubt written into the reason. Confirming the city is
  the reader's first job.

**Might it name an address?** Three strengths, in order:

1. **A street address** — `2918 Mission Street`, or the bare `400 Divisadero`
   the city writes constantly. The bare form is only trusted on a street the
   site already has pages on, and a four-digit number that runs into another
   capitalized word is a year, not an address ("2026 Mission Local reported").
2. **A street the site has pages on**, without a number.
3. **The shape of the story** — opens, closes, sold, leased, evicted, burned,
   landmarked, demolished. These are the stories that carry an address in the
   body even when the headline names only the business.

A subject that never carries a street number — a ballgame, an election, a
recipe, a weather forecast — **outranks the third of those**, and only the
third. A headline with a real address in it is queued no matter what else it is
about.

**Tuning it is expected.** `poll.py screen "<a headline>"` explains a verdict.
When a skip turns out to have been wrong, fix the table it came from and say so
in the commit — the lists in `poll.py` are the module's accumulated judgement,
not a fixed dictionary. `read.py <queue> --skipped` re-reads a run's skips and
measures what they cost; do that when you change the screen.

**`poll.py audit` scores the screen against its own record.** Every drained
queue item has an outcome — published, found and declined, or read and nothing
written — and queue files survive in git history after they are deleted. The
audit replays today's screen over all of them and prints, per feed and per rule,
how many queued stories came to anything. A rule that queues a dozen stories and
none became a finding is the next thing to tune. It fails if a change would now
skip a story that was published, so run it before committing a change to the
screen. It cannot replay skips (their queue entries keep only a title), which is
what `read.py --skipped` is for.

## Backfill: the archive behind the feed

**An RSS feed is not an archive.** Measured across the register, an open feed
carries between one and sixteen days — most of them two. So a daily poll sees
about two days of news however large `--backfill-days` is set: the floor never
binds, the feed does, and everything an outlet published before the module's
first run has never been looked at.

```bash
python3 news/tools/poll.py backfill --since 2026-07-01 --until 2026-07-31
python3 news/tools/poll.py backfill --since 2026-07-01 --until 2026-07-31 --feed sfyimby
```

What this adds is **a way of listing candidate items, and nothing else**. After
the listing it is the daily pipeline unchanged: the same screen, the same
verdict on every item, the same queue file, the same rule that an item is
considered once. There are no new concepts here, and a backfilled story reaches
a page by exactly the route a story polled this morning does.

### The routes

Each feed's `backfill` block in [feeds.json](feeds.json) names its route. A feed
with no block has no reachable archive; the note says what was tried.

| route | feeds | how |
|---|---|---|
| `paged` | mission-local, the-registry, sfyimby, the-voice-sf, and (2026-12-11) potrero-view, new-fillmore, secret-sf, kron4, thd-semaphore, gazetteer-sf, sf-heritage, local-news-matters | `?paged=N` on the feed, newest-first, until the window is passed |
| `sitemap` | sf-standard (monthly), sf-examiner (per-day) | an index of date-named children; only the ones the window touches are fetched |
| `bluesky` | sf-chronicle, sf-examiner-social | `app.bsky.feed.getAuthorFeed`, 100 posts a call, paged by `cursor` |

Four things these routes cost, all of them found by walking them:

- **A sitemap states a URL and a date and no title at all.** The slug is the
  only text there is, so the screen reads a headline reconstructed out of it —
  `/2026/08/31/lurie-moves-overhaul-500m-homelessness-contracts/` put back into
  title case, because the address patterns are written for the way a headline
  capitalizes. That reconstruction is **screen material and nothing else**: the
  module publishes a headline verbatim, and a de-hyphenated slug is not a
  headline anyone wrote. Items listed this way carry `title_from: "slug"`, and
  the real headline comes off the article at the reading stage, which `read.py`
  already prints.
- **An undated child sitemap is not a month of stories.** The Standard's index
  lists `sitemap-tags`, `sitemap-sections` and `sitemap-pages` beside its
  seventy-one months, and every entry in them carries a `<lastmod>` of the last
  time that listing changed — which for a busy tag is inside every window.
  Walked as stories they put 677 tag pages into a 294-story month. Where an
  index names any dated child, the undated ones are dropped.
- **`<lastmod>` is when the record changed, not when the story ran.** The
  Standard lists a 31 August article with a lastmod of 1 September. Where the
  outlet writes the date into the URL that is the publication date and it wins;
  `lastmod` is the fallback, for the Examiner, whose paths carry no date.
- **The end of a paged archive is a 404, not an empty page.** Both paged feeds
  serve it as a *valid RSS document* titled "Page not found" with zero items in
  it, so a walker that trusts the parse sees an ordinary empty feed. A 404 past
  page 1 ends the walk and keeps what it gathered; a 404 on page 1 is a broken
  feed and still raises.

**The Bluesky API and the Bluesky RSS share one cursor**, because the RSS
`<guid>` for a post *is* its `at://` URI, which is the API's `post.uri`. Without
that coincidence a backfill would hand every post the daily poll had already
considered back to a reader. The API is also the better view: it states the
article's real URL, which the post text does not — the Chronicle account posts
bit.ly — and carries the outlet's own headline and standfirst in the link card,
which go into the item's `summary` where the screen reads them. The item's
`title` stays the post text, as the daily route sets it, so the two routes
screen the same post the same way. Reposts are dropped.

### What "already considered" means for a window

The daily cursor remembers a few hundred item ids. A backfill cannot: a year of
one feed is thousands, and pushing those through a 300-deep ring would evict
the daily poll's own ids and make every recent story new again.

> **A backfill's memory is the window, not a list of ids.** A walked window is
> recorded in the cursor's `backfill.windows`, with its route and its counts,
> and an item whose publication date falls inside a recorded window has been
> considered.

That works because an archive, unlike a feed, states a publication date and does
not re-date a story it edits. What it trades away is a story added to an archive
after its window was walked — rare, and fixed by re-running the window with
`--force`. Two other guards run alongside it, for the overlap where a window
reaches into days the daily poll already covered: the cursor's `seen` ring, and
**every article URL the feed's items files already record a verdict on**, which
is the module's long memory and is not bounded at all.

### Batch it — the window is capped at a month

The crawling is cheap: a full walk of the two deepest paged archives is about
fifty minutes of politely rate-limited requests. **The queue is not.** Measured
over July 2026, one month of the eight routed sources lists 2,558 stories and
queues 538 of them, and stage 2 fetches and judges every queued one. That is far
past what a reading pass can drain, and a queue file is durable state somebody
then has to deal with.

So `backfill` refuses a window wider than 31 days, and refuses to list a new one
while a backfill queue is still waiting to be read. Both are overridable with
`--force`, and neither should be. Pick a window — one month, or one month of one
feed — drain it, then go again — **on the same branch**, per
[AGENTS.md → The pipeline](AGENTS.md#the-pipeline) → "A backfill is batched".
That guard only stops one branch from listing a new window on top of an
unread queue; it does
nothing to stop a *second* branch from independently walking a different
window, and a feed's own archive guarantees the two will eventually name the
same address — SF YIMBY's coverage of one project resurfaces across months.
Two backfill PRs that each started fresh off `main` will each seed or enrich
that address's page, and the second one to merge conflicts with the first. Run
the open-PR check the `/news` skill gives under "Where a run starts" before
every new window, not only once at the top of a session — including when the
open PR is one you opened yourself minutes earlier for the previous month.

| feed | route | listed in July 2026 | queued |
|---|---|---|---|
| sf-chronicle | bluesky | 1,546 | 245 |
| sf-standard | sitemap | 269 | 52 |
| the-registry | paged | 248 | 64 |
| sf-examiner | sitemap | 186 | 49 |
| mission-local | paged | 150 | 60 |
| sfyimby | paged | 60 | 21 |
| the-voice-sf | paged | 51 | 24 |
| sf-examiner-social | bluesky | 48 | 23 |

**`sfyimby` is where the addresses are.** It is development-only, its first
`<category>` is the street address itself, and the rest name the architect,
developer and contractor — the firms the root AGENTS.md allows a page to credit.
The Chronicle account is the opposite shape: it is a third of everything listed
and most of it is national wire, sport and weather.

The queue file is `queue/backfill-<since>-to-<until>.json`, named for its window
rather than for the day it was made, and its items carry `listed_by: "backfill"`.
Everything else about it — how it is drained, when it is deleted — is the same
as a daily queue's.

## Reading an article

`read.py` fetches each queued story, strips it to text, and reports every
address in it with the page it belongs to. What it prints is **evidence, not
copy.**

- **The headline is the only text of theirs we publish.** These outlets are
  alive and paying reporters, and a headline carried verbatim with the outlet
  named and linked is a citation. A summary of the article is not: never
  reproduce a sentence, a paragraph's structure, or the shape of the reporting,
  and never write our own precis of it onto a page. What you write in the items
  file is a note for the next reader of that file, not copy.
- **An address is not a fact.** "The mayor spoke at 1 Dr Carlton B Goodlett
  Place" names an address and says nothing about the building. Apply the
  ten-year test above.
- **A building with no page counts exactly as much as one with a page.**
  `read.py` says which addresses already have pages, and that is a convenience,
  not a ranking: 10,828 pages is a small slice of the city, so ranking by it
  would confine the module to the slice of San Francisco that happens to be
  documented already. The story decides, and the page is created to receive it —
  see "No page yet? Seed it" under [Rules that catch publishers
  out](#rules-that-catch-publishers-out). `--only-pages` narrows a read when you are
  triaging a long backlog by hand; it is not the default and it is not the
  order to work in.
- **Cite who did the reporting, not who relayed it.** A story that opens
  "according to a report published by Hoodline" and links it is a rewrite of
  someone else's reporting, and What Now does this often. Follow the link and
  make the original the entry: its headline, its outlet, its date and URL, and
  its citation in the items file, filed under the original outlet's items
  directory (`news/items/<its feed id>/`). Note the relaying story in the
  finding's `extra` so the next reader sees how it was found. The original's
  earlier date usually drops the entry below the homepage's twelve; that is
  the grid rule being followed, not a reason to cite the copy. If the original
  can't be reached, or its headline is unusable (it names a private
  individual), cite the relay and say why in `publish.note`. A roundup is
  fine as the original when its headline names this building's business or
  address, as Hoodline's "Castro Business Briefs: … Agile Physical Therapy
  Moves …" does; a roundup headline that doesn't name it is still declined.
  If the original is already on the page from its own feed, the relay is a
  second account: decline it under "One event, one entry".
- **The duplicate is usually already on the page, not elsewhere in the queue.**
  "One event, one entry" reads like a rule about two outlets in one morning, and
  that is its easy case. The expensive case is a filing covered again a week
  later: the earlier entry was published by an earlier run, so nothing in
  today's queue contradicts the second story and the page looks like a fresh
  target. So `read.py` prints, under each address that already has a page, the
  news entries that page carries — `already on the page: <date> <outlet> —
  <headline>`. Read those lines before extracting. If one of them is the same
  event, decline today's story and say in its note which entry carries it; the
  detail the second account adds belongs in the finding's `extra`, not in a
  second line on the timeline.

  This is measured, not hypothetical. The run of 2026-09-06 carried six
  publishable candidates and three of them were duplicates of entries the site
  had published between 24 August and 1 September — The Registry's West Portal
  and Marina stories and WhatNow's JETSET Pilates story. All three had been
  written onto pages before the check was made by hand.

- **A paywall that cuts off after the lede is not a source you can extract
  from.** Record what you could read and mark the item unpublished with the
  reason. The Registry and the Chronicle both do this.
- **Some article pages refuse a fetcher (Hoodline answers 403) while their feed
  syndicates the whole story.** `read.py` falls back to the feed's own copy.
  That text stays in memory: source text is never committed, per
  research/AGENTS.md → "Corpora on disk".
- **A feed's title is not always the headline, and its link is not always the
  article.** A social feed carries a post *about* a story: the sf-chronicle feed
  is a Bluesky account, so its title is a teaser sentence and its link a bit.ly
  shortlink. Neither can be published — the headline is the only text of theirs
  a page carries, and a shortlink is not a citation anyone can check. So
  `read.py` reads the headline off the article itself and follows the link to
  where it lands, printing them as `headline:` and `article:` **whenever they
  differ from what the feed said**; build the citation from those lines when
  they appear, and from the feed when they do not. A run over well-behaved feeds
  prints neither.

  This cost the module three findings once. The run of 2026-08-28 extracted
  them, resolved them, and then could not publish any of them, because it had a
  teaser where the headline goes; they sat pending for two days until a run read
  the headlines by hand.
- **One story has several headlines, and they are not interchangeable.** The
  Examiner serves three different strings for one article: an `<h1>` on the
  page, a shorter `og:title` for shares, and a third `<title>` for search. **The
  one that goes on a page is the `<h1>`** — what a reader sees at the top of the
  article is what "the headline, verbatim" means. `read.py` reports that one,
  and prints `(og:title: …)` underneath when the outlet's share copy says
  something else, so the choice is visible rather than made silently. Take the
  `og:title` only when there is no `<h1>` to be had, and say so in the finding's
  note. The JSON-LD `headline` is search copy on every outlet measured here and
  is not offered at all.
- **Never let a story's own words about a person into the repo.** See
  [AGENTS.md → Privacy](AGENTS.md#privacy--the-hardest-rule-here).

## The entry and its markup

A resolved item becomes one `historical_record` entry:

```json
{ "date": "2026-08-14",
  "kind": "construction",
  "headline": "Mission Laundromat Site That Fueled S.F. Housing Wars Finally Rises as Apartments",
  "outlet": "Hoodline",
  "url": "https://hoodline.com/2026/08/…",
  "source": "hoodline-2026-08-14" }
```

with the matching citation in `sources`:

```json
{ "id": "hoodline-2026-08-14",
  "name": "Hoodline, “Mission Laundromat Site That Fueled S.F. Housing Wars Finally Rises as Apartments,” 14 August 2026",
  "query": "https://hoodline.com/2026/08/…",
  "retrieved": "2026-08-16" }
```

`python3 scripts/seed_pages.py render <path to the page>` then regenerates
`index.html`, where the entry becomes one `.vtl-item` — the headline in
italics, the outlet as the link, no meta row. You write the JSON above and
nothing else; the markup here is what to expect, not what to type:

```html
<li class="vtl-item">
  <div class="vtl-date">Aug 14, 2026</div>
  <p class="vtl-desc"><em>Mission Laundromat Site That Fueled S.F. Housing Wars Finally Rises as Apartments</em> — <a href="https://hoodline.com/2026/08/…">Hoodline</a></p>
</li>
```

## Rules that catch publishers out

- **The headline goes up verbatim, so read it as something we are publishing.**
  It is the outlet's wording, quoted as a citation, which is what makes it fair
  to reproduce — but it is now the only text on the page from this story, and
  every rule below applies to it rather than to a sentence we wrote.
- **A headline that names a private individual cannot go on a page.** Eviction,
  arrest, crime and death stories routinely name people in the headline, and
  the root [AGENTS.md](../AGENTS.md) forbids naming residents, tenants, owners
  and occupants. There is no rewriting your way out of it, because we no longer
  write the entry: if the headline names someone who is not an architect,
  builder, developer or firm, decline the story. `publish.status: declined`
  with the reason.
- **Never edit a headline** — not to trim it, not to fix its capitalization, not
  to drop the outlet's brand from the end. A quoted headline that has been
  altered is no longer a citation. If a headline is unusable, the entry is
  unusable; decline it.
- **One source id per article**, `<feed-id>-<YYYY-MM-DD>`, following the
  newspaper convention already on the site (`loc-sf-call-1901-04-06`). Two
  stories from one outlet on one page are two ids, suffixed `-2`.
- **The date is the event's date where the story gives one**, and the article's
  publication date otherwise. A store that opened on the Thursday is dated the
  Thursday, not the Friday it was written up.
- **The `description` in the items file stays.** It is the extractor's record of
  what the story actually said and why it earned an entry — evidence for the
  auditor, the thing a reviewer checks the headline against. It simply never
  reaches a page now.
- **No page yet? Seed it.** Most news addresses are in this state, and a fact
  parked in an items file waiting for a page nobody creates is a fact nobody
  reads. Seeding is a stage of this pipeline, not a question to put to a human:
  name the parcels in a manifest under `research/manifests/news-<batch>.json`,
  seed them, and put the entries on the pages in the same PR that extracted
  them.

  ```bash
  python3 research/tools/resolve_eas.py apply news/items/<feed>/<batch>.json
  python3 scripts/seed_pages.py seed-list --manifest research/manifests/news-<batch>.json
  python3 scripts/build_site.py
  python3 research/tools/check.py --index
  python3 scripts/validate.py
  ```

  Everything the seeder does elsewhere holds here — root
  [AGENTS.md](../AGENTS.md) → "Page lifecycle" is unchanged. It creates only
  pages that don't exist, it leaves every existing page alone, it rebuilds the
  street hubs it touched, and what it writes is a first draft whose every fact
  came from a DataSF API. Read a sample of the drafts before committing them,
  the same as any other seed.
- **The manifest's numbers must be derived the way the resolver derives them.**
  `resolve_eas.py` unions the addresses reached through a parcel's retired APNs,
  so a manifest built from the active APN alone can name the page at a different
  street number than the finding resolved to. The numbers and the lead are in
  the resolution's own `method` — "EAS puts 300, 330, 350, 360 BAY ST on that
  parcel, so … the lowest, 300" — so take them from there rather than from the
  number the story printed, and check the manifest's `apn`, `area` and
  `street_slug` against `resolution.apn` and `resolution.path`.
  `research/manifests/news-2026-08-16.json` is the worked example: 350 Bay
  Street resolves to a page at 300 Bay Street.
- **Seeding writes a manifest, and the manifest is indexed.**
  `research/findings/INDEX.md` tabulates `research/manifests/*.json` as well as
  the findings files, so every news run that seeds a page leaves it stale.
  `research/tools/check.py` fails on that, and CI runs it — so a run that
  checked only `news/tools/check.py` and `scripts/validate.py` passes locally
  and fails on the pull request. Rebuild it with
  `python3 research/tools/check.py --index` alongside the other derived
  indexes.
- **A condominium is a building page, not a refusal (#446).** The resolver
  files a fact on a condominium unit at the building's path, and `seed-list`
  writes the building with a page per unit. Facts go on the building's
  `data.json`; a unit page carries only roll and permit data. A building
  split into airspace parcels on one map lot, classed as offices, shops or a
  hotel, is written the same way — see
  [REFERENCE.md → Condominium buildings](../REFERENCE.md#condominium-buildings).
- **A parcel the seeder refuses is not a page to force.** It skips parcels
  with no row on the current roll, and a condominium whose units another page
  already documents, and prints the reason for
  each. That is the site's rule about what may be a page, and it outranks the
  story: leave the finding at `publish.status: "pending"` with the seeder's
  reason in the note, and it stays in the items file as a fact with nowhere
  legitimate to go.
- **A seeded page's own data may contradict the story that prompted it.** The
  roll described 2740 McAllister as a one-storey house built 1900 five years
  after it was demolished. That is an `unknowns` sentence, not something to
  quietly drop from either side. Keep such a note only while the page still
  shows the claim it contradicts — usually in the headline itself.
- **The page is only half of it.** The same headline goes on the homepage's
  news grid in the same PR — see [The homepage grid](#the-homepage-grid) below.
- `python3 scripts/validate.py` must pass — it asserts `index.html` is exactly
  what the renderer produces from `data.json`, so re-render before you commit.

## The homepage grid

A story that reaches a page reaches the homepage too. The root
[index.html](../index.html) is a map, and the news rides on it: a folded,
frosted **In the news** list at the map's foot (`<details class="map-news">`),
holding `.place-cards.news-cards` — the **twelve** most recent news entries on
the site, newest first. The list is copied onto every neighborhood hub's map
too (`seed_pages.map_into`), and below the map the homepage carries the San
Francisco hub. The cards keep their full markup, picture included, so
everything that reads the grid still finds it; the overlay just hides the
pictures.

**An entry is not published until its card is in.** The pages this module writes
are mostly pages nobody has a reason to visit yet, on streets the site had never
heard of that morning; the homepage is the only thing that puts a day's news
where a reader will actually meet it. A fact filed on a page nobody opens is the
failure this module exists to avoid, and it does not stop being that failure
because the fact is on a page rather than in an items file.

The card is picture, then address, with two lines hung underneath it: the
headline, verbatim and unlinked, and beneath it the outlet's name, which is the
link to the article. The building is what the card names first; the news is what
it says about it. The same shape as a news entry on an address page.

**The grid is also the map's data.** The script at the foot of the homepage
reads these cards — the `location`, the label, the headline, the outlet and its link — and
draws each one on the map as a pulsing dot in the cool data hue, against the
brick of the thousands of ordinary addresses, with the story on the card a click opens.
There is no second file: a card added is a dot added, a card dropped is a dot
dropped, and a card with a `location` that does not parse is silently missing
from the map. That is one more reason `location` is copied from the page's
`data.json` verbatim and never typed by hand.

```html
<li>
  <a href="/san-francisco/mission/mission-street/2918/">
    <ktp-streetview location="37.750313,-122.418539" label="2918–2920 Mission Street">
      <figure class="media">
        <div class="media-empty">
          <span class="ic ic-pin"></span>
          <span>37.7503, −122.4185</span>
        </div>
      </figure>
    </ktp-streetview>
    <span class="card-label">2918–2920 Mission Street</span>
  </a>
  <p class="card-news"><em>Mission Laundromat Site That Fueled S.F. Housing Wars Finally Rises as Apartments</em><a class="card-outlet" href="https://hoodline.com/2026/08/…">Hoodline<span class="card-ext">&nbsp;<span class="ic ic-link" aria-hidden="true"></span></span></a></p></li>
```

**The picture and the address are one link**, to the building's page, so they
highlight together on hover and a reader sees them as one destination. Keep the
label a `<span class="card-label">` inside that `<a>` — the map reads the page's
URL off it. **Link the outlet, not the headline.** A headline that went somewhere else looked exactly like them,
and a reader could not tell which click left the site. The outlet's name reads as
a publication, and the `ic-link` glyph after it marks it as the one link on the
card that leaves. **Copy that `card-ext` wrapper exactly:** an inline-block is a
line-break opportunity in its own right, so a bare `&nbsp;` does not stop the
browser stranding the icon alone on a line; the nowrap wrapper, with no
whitespace ahead of it, keeps it on the last word.

**Where the page has its own photo, the card shows it.** A page with a `photo`
in its `data.json` (see [REFERENCE.md → `photo`](../REFERENCE.md#photo)) shows
it in Street View's place, and so does its card: keep the `<ktp-streetview>`
element and its `location`, and put the photo's `<img>` in the figure instead
of the `.media-empty` placeholder. `validate.py` prints the exact block when a
card lags its page. No credit line on the card — it links to the page, which
carries it.

**The grid also decides what an address page leads with.** While a building has
a card here, its page repeats that story under the hero (`.news-now`, see
[shared/BLOCKS.md](../shared/BLOCKS.md#in-the-news--news-now)), found by matching
the card's outlet link to the entry's `url`. So the card's `href` must be the
entry's `url` exactly, and the grid change has to be followed by a render —
`build_site.py` does both pages and grid in one go.

- **Twelve, and the newest are the twelve.** The new card goes on the top and
  the oldest comes off the bottom. Nothing generates this list — it changes only
  because an agent changed it, and a run that published an entry and left the
  grid alone left the job half done.
- **Order by the entry's date** — the same date that put it on the timeline,
  which is the event's date and not the date of the run.
- **One card per page.** A second story on a building that already holds a card
  replaces that card; it does not earn the building a second one.
- **The address is the page's, the headline is the outlet's.** `location` is
  `coordinates` from `data.json` verbatim, the label is the page's address up to
  the comma (`2918–2920 Mission Street`), and the placeholder coordinates are
  four decimals with a real minus sign (−), matching the other cards.
- **Every rule for putting an entry on a page applies here unchanged.** The
  headline is quoted verbatim and never edited, the outlet is named, and a
  headline that names a private individual is declined. A headline that cannot
  go on a page cannot go on the homepage — there is no lighter bar here because
  the homepage is the more public of the two.
- **A declined or pending item has no card**, the same as it has no entry. The
  grid is a view of what is on the pages, so anything in it can be checked
  against the page it names.
- **A backfilled entry usually earns no card, and that is not a half-done job.**
  The grid holds the newest twelve by the entry's date, and an entry recovered from
  an outlet's archive is old by construction — the first backfill published
  sixteen entries dated July 2026 against a grid whose oldest card was dated
  September. Every one was correctly left off. The rule above — that an entry is
  not published until its card is in — was written for a daily run, where every
  entry is the newest thing on the site; on a backfill the same rule reads
  *compare the date and take the newest twelve*, which normally means changing
  nothing. Only a backfill into a window newer than the grid's oldest card
  changes it, and then by the ordinary rule.

`python3 scripts/validate.py` covers the homepage like any other page, so run it
after editing the grid.

## Running it unattended

Stages 3–5 also run as scripts, with no agent session in the loop: a local
model answers one short, structured question per article, and everything a rule
can decide is decided by code. That is how the pipeline runs on a schedule on a
machine with [Ollama](https://ollama.com); the model is `qwen3.8:27b` unless
`--model` or `NEWS_MODEL` says otherwise. Every rule in this file and in
[AGENTS.md](AGENTS.md) binds the scripts exactly as it binds an agent.

```bash
python3 news/tools/routine.py run                # one whole run, now
python3 news/tools/routine.py run --no-push      # all of it, but no push and no PR
python3 news/tools/routine.py install --hour 7   # a daily launchd agent (macOS)
python3 news/tools/publish.py all <batch> --all-pending   # stages 4–5 alone
```

**`routine.py`** is the skill's "Where a run starts" and its ladder, in order:
continue on the open news PR (merging `main` in, taking `main`'s side of
`corpus.jsonl` or a hub `index.md` and rebuilding; any other conflict stops the
run) or branch `news/<date>` off `main`; extract any queue a previous run left;
poll, then commit and push the queue and cursors before anything else; extract
today's queue with `extract_ollama.py`, commit and push; `publish.py all`, with
every pending finding anywhere included; rebuild and run every check CI runs;
then delete each drained queue — a queue whose extraction failed for some items
keeps exactly those — commit, push, and open or extend the PR with the run's
counts, what it published, what is pending and why, and deploy-preview links.
It refuses a dirty working tree, never pushes to `main`, returns the checkout to
the branch it found, and needs a Python of 3.10 or newer (it finds one through
`uv` when `python3` is the system's 3.9).

**`routine.py backfill`** works through the archive backlog with the same
stages, one window at a time: the month just behind what a feed has been read
to (its earliest walked window, or two weeks before its first daily items
file), newest month first across every routed feed and, within a month, the
higher-yield feed first (SF YIMBY, The Registry, Mission Local, the Standard…).
Each window is listed, committed, read, published, committed and drained before
the next is listed, so the batching rule above holds by construction, and every
window is on the one open news PR. It stops at `--stop-at`, when a window's
extraction leaves items queued, or when a feed's archive lists nothing. `install
--backlog` schedules it nightly (01:00 to 06:30, after the evening hours the Mac is in use); the daily run waits for its
lock rather than racing it.

`backfill --continuous` (`make news-start`; `make news-stop` ends it) is the same walk started by hand and left going: pass
after pass on the one PR, until `routine.py stop` (it finishes the window it is
on, updates the PR and exits) or Ctrl-C. A pass that stops — Ollama down, a
conflict, a failing check — is logged and retried ten minutes later; a queue
whose read failed is retried by the next pass; with no window left it looks
again every 30 minutes. It lets go of the lock between passes, and a waiting
daily run marks itself so the backlog starts no new window until it is done.

`routine.py start` launches that continuous walk (or, with `--daily`, one daily
run) as a detached process that outlives the Terminal or window that started it,
logging to `~/Library/Logs/`; `stop --cancel` withdraws a stop request. Every
run also writes its own lines, dated and with its pid, to
`.cache/news-routine/routine.log`, notes itself in `.cache/news-routine/procs/`
and, in the backlog, the window it is on in `window.json`. `routine.py status`
reads those back (`--json` for a program, `--pr` to also ask GitHub for the
open news PR). [`news/app/runner.html`](app/runner.html) is a desktop app on
``start`, `stop` and `status`: a window and a menu-bar item with Start, Stop
after this window, Run the daily run now, the window being walked, Ollama's
state, the news PR and the log. It is published as a Claude artifact; install
it from the Claude desktop app with Install as app, and republish it from this
file when it changes.

**`publish.py`** is stages 4–5, one subcommand each:

- `resolve` runs `resolve_eas.py apply` on the batch's items files. An older
  file with a pending finding is never re-applied whole — `apply` recomputes the
  published findings in it too — so its unresolved findings are re-decided one
  at a time through the resolver's own `decide`.
- `manifest` writes `research/manifests/news-<batch>.json` with the resolver's
  `build_manifest`: numbers, lead, APN, area and street slug come from the
  resolution and EAS, condominium and airspace buildings are written the way
  the seeder expects, and an entry whose directory disagrees with the
  resolution's path stops the run.
- `seed` runs `seed-list` and records each parcel's outcome. A parcel it refuses
  leaves its finding `pending` with the seeder's own line as the note.
- `publish` writes the entry and its citation, and holds or declines on any
  doubt: the article never prints the street number the finding resolved on
  (pending: an extractor will supply an address the story did not give, which
  once put Transamerica Pyramid stories on three other buildings); the article already on the page (declined, naming the entry); a date
  in the future; a site with no registered feed to name as the outlet; an
  event day the article does not print (the entry takes the article's own
  publication date instead, since a model will turn "in 2025" into 2025-01-01); a
  headline that is not, character for character, the article's own `<h1>`,
  share title or feed title (pending — it goes up verbatim or not at all). Then
  one model call answers what a rule cannot: does the headline name a private
  individual (declined), is the outlet relaying another's reporting (pending —
  cite the reporting, not the relay), does a page entry already report the same
  event (declined, naming it), and what the article plainly states about a
  standing building. Those fields are checked before they are written: only for
  a standing building and never for a permit or proposal kind, only a value the
  article prints, a firm or person only where the article gives it that role in
  words beside the name (an owner is not a developer), only into an empty field (a disagreement becomes an
  `unknowns` sentence), and a completion year that differs from the roll's is
  recorded in `completed_conflict` with the roll left alone.
- `grid` rebuilds the twelve cards from the cards already there and the entries
  just published: newest first by the entry's date, one card per page, the
  card's `location` and label read from `data.json`, the page's photo where it
  has one. A card kept is kept byte for byte.

**A pending note somebody wrote is theirs.** The scripts retry only a finding
whose note is empty, the extractor's own, or one of their own mechanical
blockers (the resolver, the seeder, the model being down). A note like
"Blocked: the story names a complex, not a building" is a judgement, and a
script that re-decided it would publish exactly what someone declined to
publish. The resolver is still re-run on those findings, and a run's log says
when one now resolves, so a person can re-read the note and decide.

A finding the scripts leave `pending` is a question for a person, and the PR
says what each one is waiting on.

## Items files

`items/<feed-id>/<batch>.json`, where the batch is the run date. They are
[research findings files](../research/findings/README.md) — same schema, same
resolver, same rule that an entry is never deleted once written:

- `source_id` is the feed id; the directory name matches it.
- **`kind` describes the fact, not the source** — `sale`, `construction`,
  `development`, `occupancy`, `fire`, `eviction`, `designation`. A sale is a
  sale whether it came from The Registry this week or the Call in 1901, and the
  citation is what says where it came from. `kind: "news"` says nothing about
  what happened, and the timeline is a list of things that happened.
- `citation.label` names the outlet, the headline and the date; `citation.url`
  is the article.
- `raw.text` is the shortest span that justified the extraction. **It never
  reaches a page**, and it is the one place a source's own words may sit.
- **`resolution` belongs to the resolver; a refusal goes in `publish`.**
  `resolve_eas.py apply` rewrites the whole `resolution` object every time it
  runs, so a hand-written `rejected` there is silently replaced the next time
  anyone resolves the file. A decision *not* to put a fact on a page is
  `publish: {"status": "declined", "note": "…"}` — nothing else touches that
  field, and the note is where the judgement is recorded. Decline generously
  and delete nothing: a declined finding is the record that the story was read
  and considered.
- **`conflict` means the *address* is disputed, and nothing else.** The
  resolver reads that field as "this record states two addresses" and switches
  to its adjudication path, which prints archive language about a catalogue
  title and an archivist's note that has no meaning here. A story that
  disagrees with itself about a building's size or its acreage records that in
  `extra`, not in `conflict`.
- **A story that names a building but not its number can still be placed.** If
  one page's own data already gives the building that name (`git grep -l -F
  "<name>" -- 'san-francisco/**/data.json'`), write `address_as_written` as
  `Central Tower (701 Market Street)`, set the street fields to that page's
  number, keep the original wording in `extra.address_first_recorded`, and
  resolve it. A story about a park or plaza goes on its `place.json` the way
  research/RUNBOOK.md → "A place in a park, not the parcel" says. Several
  dozen findings sat `pending` for want of a number a page already held.
- An item whose address has no page is a page to seed, not an item to shelve;
  the resolver's "the parcel is the publisher's to seed" note is addressed to
  this pipeline. Record the seeding in `publish.note`, naming the manifest, so
  the page's origin is auditable from the finding. An item that names no usable
  address is still written, `rejected`, with the reason — that is what stops it
  being read again.

Validate with `python3 news/tools/check.py`.

