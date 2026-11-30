#!/usr/bin/env python3
"""Regenerate sitemap.xml and sitemaps/ from the content tree. Stdlib only.

`sitemap.xml` is a <sitemapindex>, not a flat list of URLs. Its children are
one file per neighborhood, plus `sitemaps/hubs.xml` (the homepage, the city
index and the neighborhood hubs) and `sitemaps/historic-districts.xml` (the
district hubs). The split is not about the 50,000-URL limit — the whole site
fits in one file with room to spare — it is about getting an answer back:
Search Console reports coverage per submitted sitemap, so one sitemap per
neighborhood turns the coverage report into a per-neighborhood indexation
diagnostic. A single file can only say how many of seventeen thousand
near-identical pages are indexed, which is the one number that tells you
nothing about what to do next.

Every URL carries a <lastmod> sourced from the newest `sources[].retrieved`
date on the page's data.json. That field is the right one precisely because it
only moves when the page's facts do: a lastmod that advances on every rebuild
teaches crawlers to ignore it, which is worse than having none. Hub pages take
the newest lastmod among the pages below them, so a hub is "modified" exactly
when something it lists is. A page with no date to stand on gets no <lastmod>
rather than a guessed one.

Two kinds of page are published but left out (#757), so the sitemap names
the pages worth a search engine's time and not the templated mass around them:

- condominium unit pages, which also carry `noindex, follow`
  (`seed_pages.UNIT_ROBOTS`): a few roll figures for one flat, near-identical
  across fourteen thousand pages;
- address pages whose every source is one of the standard city datasets
  (`CITY_DATASETS`): assessor, permits, planning, addressing. Those facts are
  already on the city's own sites. The page comes back into the sitemap on
  the next build after research or the news adds any other source to it.

Both stay live, linked from their hubs and buildings, and on the map.

No <changefreq> or <priority>: Google ignores both, and a field nothing reads
is a field that can only be wrong.

Run from anywhere: python3 scripts/build_sitemap.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = json.loads((ROOT / "shared" / "site-config.json").read_text())["site_url"].rstrip("/")
CONTENT = ROOT / "san-francisco"
SITEMAP_DIR = ROOT / "sitemaps"
DISTRICTS = "historic-districts"
ADDRESS_DIR = re.compile(r"^\d+[a-z]?$")  # 123, 123a — same as validate.py
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# A hub's list of what lies beneath it lives in its index.html — the one copy
# of it, since the list was collapsed out of index.md. Same <li> shape
# validate.hub_html_items reads.
HUB_ITEM = re.compile(r'<li><a href="([^"]+)"')


NOINDEX = '<meta name="robots" content="noindex">'
UNIT_DIR = re.compile(r"^unit-[a-z0-9-]+$")  # seed_pages.UNIT_DIR
# The bulk datasets every address page is seeded from (DATA-SOURCES.md). A
# page cited to these alone says nothing the assessor, DBI and Planning do not
# already publish. Deliberately not here: a registered business, a POPOS or a
# 1% art piece, which put something on the page a reader came for.
CITY_DATASETS = frozenset({
    "sf-eas-addresses", "sf-assessor-roll", "sf-assessor-roll-building",
    "sf-building-permits", "sf-planning", "sf-parcels", "sf-historic-districts",
})


def forwards(html_path: Path) -> bool:
    """A forwarding page — the address of a parcel that is wholly one park,
    sending the reader to the park's page (`seed_pages.forward_html`). It is
    not a page to submit: its canonical is the park."""
    with html_path.open(encoding="utf-8") as f:
        return NOINDEX in f.read(600)


def city_data_only(data: dict) -> bool:
    """Whether an address page's data.json cites nothing but city datasets."""
    ids = {s.get("id") for s in data.get("sources") or [] if isinstance(s, dict)}
    return bool(ids) and ids <= CITY_DATASETS


def left_out(page_dir: Path) -> bool:
    """Whether a published page is kept out of the sitemap (#757): a unit
    page, or an address page with nothing but city data. validate.py asks the
    same question before it calls a page missing from the sitemap."""
    if UNIT_DIR.match(page_dir.name):
        return True
    if not ADDRESS_DIR.match(page_dir.name):
        return False
    try:
        data = json.loads((page_dir / "data.json").read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False  # a page we cannot read is listed; validate.py complains
    return isinstance(data, dict) and city_data_only(data)


def page_dirs() -> list:
    """Every directory that publishes an index.html, deepest last."""
    dirs = [ROOT] if (ROOT / "index.html").exists() else []
    if CONTENT.exists():
        dirs += [p.parent for p in sorted(CONTENT.rglob("index.html"))
                 if not forwards(p)]
    return dirs


def address_lastmods() -> dict:
    """Newest sources[].retrieved per address, place or unit page — the only
    first-hand dates."""
    dates = {}
    sources = sorted(CONTENT.rglob("data.json")) if CONTENT.exists() else []
    places = sorted(CONTENT.rglob("place.json")) if CONTENT.exists() else []
    # A condominium unit's page (seed_pages.UNIT_FILE) dates the same way.
    units = sorted(CONTENT.rglob("unit.json")) if CONTENT.exists() else []
    for data_path in sources + places + units:
        if data_path.name == "data.json" and not ADDRESS_DIR.match(data_path.parent.name):
            continue
        try:
            data = json.loads(data_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue  # validate.py is what complains about this
        retrieved = [s.get("retrieved") for s in data.get("sources") or []
                     if isinstance(s, dict) and DATE.match(str(s.get("retrieved")))]
        if retrieved:
            dates[data_path.parent] = max(retrieved)
    return dates


def listed_addresses(page_dir: Path) -> list:
    """The address pages a hub's index.html lists, resolved against the tree.

    Buildings only, not the streets a hub also links for navigation: a street
    hub would drag in every building on it, including the ones this hub does
    not list, and the date would then move for a page that did not change.
    """
    html_path = page_dir / "index.html"
    if not html_path.exists():
        return []
    out = []
    for m in HUB_ITEM.finditer(html_path.read_text(encoding="utf-8")):
        if "://" in m.group(1) or m.group(1).startswith("#"):
            continue
        href = m.group(1)
        target = (ROOT / href.lstrip("/")) if href.startswith("/") else (page_dir / href)
        target = Path(target).resolve()
        if ADDRESS_DIR.match(target.name) and (target / "index.html").exists():
            out.append(target)
    return out


def resolve_lastmod(page_dir: Path, own: dict, below: dict, cache: dict):
    """A page's lastmod: its own date, or the newest among the pages below it.

    "Below it" is the page tree for every hub but one. A district hub has no
    directory of its own to hold pages — the buildings in a district live under
    their streets — so its content is the list of buildings it names, and its
    lastmod is the newest date among those.
    """
    if page_dir in cache:
        return cache[page_dir]
    dates = [own[page_dir]] if page_dir in own else []
    children = below.get(page_dir, [])
    if not dates and not children:
        dates = [own[p] for p in listed_addresses(page_dir) if p in own]
    dates += [d for d in (resolve_lastmod(c, own, below, cache) for c in children) if d]
    cache[page_dir] = max(dates) if dates else None
    return cache[page_dir]


def group_of(page_dir: Path) -> str:
    """Which child sitemap a page belongs in.

    The homepage, the city index and the neighborhood hubs go together in
    `hubs`: they are the handful of pages that have to be indexed, and a
    coverage report on 44 URLs is readable page by page. Everything under a
    neighborhood — its street hubs and its addresses — goes in that
    neighborhood's file, which is the number worth watching.
    """
    if page_dir == ROOT:
        return "hubs"
    parts = page_dir.relative_to(ROOT).parts[1:]  # drop "san-francisco"
    if not parts:
        return "hubs"
    if parts[0] == DISTRICTS:
        return DISTRICTS
    return parts[0] if len(parts) > 1 else "hubs"


def url_for(page_dir: Path) -> str:
    if page_dir == ROOT:
        return "/"
    return "/" + page_dir.relative_to(ROOT).as_posix() + "/"


def xml(root_tag: str, entries: list) -> str:
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             f'<{root_tag} xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for tag, loc, lastmod in entries:
        mod = f"<lastmod>{lastmod}</lastmod>" if lastmod else ""
        lines.append(f"  <{tag}><loc>{SITE}{loc}</loc>{mod}</{tag}>")
    lines.append(f"</{root_tag}>")
    return "\n".join(lines) + "\n"


def main() -> None:
    dirs = page_dirs()
    own = address_lastmods()
    # The published tree, not the filesystem: a hub rolls up the pages the site
    # actually serves under it, and nothing else that happens to sit on disk.
    below = {}
    for d in dirs:
        below.setdefault(d.parent, []).append(d)
    cache = {}
    lastmod = {d: resolve_lastmod(d, own, below, cache) for d in dirs}

    # A hub's lastmod above still rolls up every page it lists, listed here or
    # not: the hub changed when they did.
    held = {d for d in dirs if left_out(d)}
    groups = {}
    for d in dirs:
        if d not in held:
            groups.setdefault(group_of(d), []).append(d)

    # hubs first, then the districts, then the neighborhoods in order — the
    # same top-down reading order the site itself has.
    order = sorted(groups, key=lambda g: (g != "hubs", g != DISTRICTS, g))

    SITEMAP_DIR.mkdir(exist_ok=True)
    index = []
    for group in order:
        pages = sorted(groups[group], key=url_for)
        child = SITEMAP_DIR / f"{group}.xml"
        child.write_text(
            xml("urlset", [("url", url_for(p), lastmod[p]) for p in pages]),
            encoding="utf-8")
        newest = max((lastmod[p] for p in pages if lastmod[p]), default=None)
        index.append(("sitemap", f"/sitemaps/{group}.xml", newest))

    (ROOT / "sitemap.xml").write_text(xml("sitemapindex", index), encoding="utf-8")

    # A neighborhood that is renamed or removed would otherwise leave its
    # sitemap behind, still submitted and still listing pages that 404.
    keep = {f"{g}.xml" for g in groups}
    stale = [f for f in sorted(SITEMAP_DIR.glob("*.xml")) if f.name not in keep]
    for f in stale:
        f.unlink()

    listed = [d for d in dirs if d not in held]
    undated = sum(1 for d in listed if not lastmod[d])
    units = sum(1 for d in held if UNIT_DIR.match(d.name))
    print(f"sitemap.xml written with {len(index)} child sitemap(s), "
          f"{len(listed)} URL(s) total")
    print(f"     left out: {units} unit page(s), "
          f"{len(held) - units} city-data-only address page(s)")
    if undated:
        print(f"     {undated} page(s) with no source date carry no <lastmod>")
    for f in stale:
        print(f"     removed stale {f.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
