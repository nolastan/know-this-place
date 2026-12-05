#!/usr/bin/env python3
"""Seed and re-render address pages from the DataSF APIs. Stdlib only.

Two commands write address pages, and what separates them is the page that
already exists:

- **`seed` creates, and only creates.** It writes the first draft of a page
  that doesn't exist yet — nothing more. Every fact on a fresh address page
  comes from an API, so producing that draft is a data job, not a writing one.
  A directory that already holds a `data.json` is skipped, whether the page was
  seeded a minute ago or written by a person last year.
- **`render` re-renders, and only re-renders.** `data.json` is the source of
  truth for an address page and `index.html` is its build artifact, so `render`
  rewrites the artifact from the source in place: change a fact in `data.json`,
  run `render` on the path, and never open the HTML. It is idempotent — a
  second run over the same path changes nothing — and it reads nothing but the
  `data.json` files it is pointed at, so it needs no network and no cache.

A page whose HTML a person genuinely maintains by hand sets `"rendered": false`
in its `data.json`. `render` skips it and `validate.py` skips its parity check,
which also means it stops picking up site-wide design changes and goes stale
silently. That is a real cost, so `validate.py` prints how many pages have
taken the opt-out on every run.

`render` does not touch hub pages: a page's `hook` reaches its street hub
through `hubs`, which is a separate command for the separate reason that hubs
are assembled from many pages at once.

Usage:
  python3 scripts/seed_pages.py fetch --neighborhood "Castro/Upper Market"
  python3 scripts/seed_pages.py plan  --neighborhood "Castro/Upper Market"
  python3 scripts/seed_pages.py seed  --neighborhood "Castro/Upper Market" \
                                      --city san-francisco --area castro
  python3 scripts/seed_pages.py seed-list --manifest research/manifests/popos-public-art.json
  python3 scripts/seed_pages.py render san-francisco/castro/castro-street/744
  python3 scripts/seed_pages.py render san-francisco          # the whole city
  python3 scripts/seed_pages.py names --neighborhood "Castro/Upper Market"
  python3 scripts/seed_pages.py hubs  --city san-francisco --area castro
  python3 scripts/seed_pages.py places --manifest research/manifests/rpd-places.json

`places` is `seed-list` for the fifth page type: a park, plaza or named place
inside a park, which has no street number of its own and so no address page.
Its source is `place.json`, it lives at `/<city>/<area>/<place-slug>/`, and
`render` re-renders it exactly as it does an address page.
"""
from __future__ import annotations

import argparse
import collections
import functools
import hashlib
import html
import json
import math
import re
import os
import posixpath
import sys
import time
import urllib.parse
import urllib.request
import zoneinfo
from datetime import date, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "shared" / "site-config.json").read_text())
SITE = CONFIG["site_url"].rstrip("/")
REPO = CONFIG["repo_url"].rstrip("/")
CACHE = ROOT / ".cache"
UA = {"User-Agent": "know-this-place-seeder/1.0"}

# An address page's directory is its bare street number: `4127`, `4127a`. Hub
# directories (city, neighborhood, street) never match, which is what makes
# "walk this path and render the address pages under it" unambiguous.
# `validate.py` imports this rather than keeping a second copy.
ADDRESS_DIR = re.compile(r"^\d+[a-z]?$")

# Every top-level key an address page's `data.json` may carry. `validate.py`
# rejects anything outside this set — issue #148's second half, after the
# first migrated the handful of competing spellings the corpus had
# accumulated (`aliases`/`also_known_as` for `also_addressed`, `building_history`
# for `building` + `historical_record`, `historic_districts` for
# `historic_district` + `also_in_districts`, `open_questions` for `unknowns`,
# `permits_note` for `permit_summary.note`, `planning_name` for `survey_name`).
# A key that renders through a block in shared/BLOCKS.md belongs here; a
# genuinely one-off fact that has no other home (`address_note`,
# `survey_name_note`, `additional_parcels`) belongs here too, rather than
# inventing a synonym of something already listed. Nothing else does — a typo
# or a new synonym should fail loudly here rather than silently render as
# nothing, which is how the corpus accumulated the spellings above.
ADDRESS_TOP_LEVEL_KEYS = frozenset({
    # Identity and location, on every page.
    "address", "path", "block", "lot", "apn", "eas_baseid", "coordinates",
    "parcel", "assessment", "historic_status", "sources",
    # The record.
    "permits", "permit_summary", "permits_omitted", "historical_record",
    "historic_survey", "historic_district", "also_in_districts", "building",
    "survey_name", "notable_residents", "narrative", "unknowns", "occupants",
    "businesses", "hook",
    # Address and parcel shape a page needs only sometimes.
    "address_range", "street_numbers_on_parcel", "also_addressed",
    "additional_parcels",
    # A condominium building's unit parcels, each a page one level down
    # (`condo_units`); the building itself has no APN.
    "condominium",
    # Rare, legitimate one-offs with no other home — not synonyms of
    # anything above, so a migration would have nowhere to send them.
    "address_note", "survey_name_note", "adjoining_public_stair",
    "building_type", "sub_area", "city_landmark", "public_art",
    "public_open_space",
    # An openly licensed photograph, shown in Street View's place (`facade_media`).
    "photo",
    # The `seed_pages.py render` opt-out (see `renders`).
    "rendered",
})

# One `businesses` entry's keys (see `business_card_html`). A business is the
# trading name at a door, never the people behind it, so there is no key here
# that could hold an owner.
BUSINESS_KEYS = frozenset({
    "name", "kind", "address", "opened", "closed", "ownership_changed", "source",
})

# The same closed vocabulary, one level down. `ADDRESS_TOP_LEVEL_KEYS` checked
# the top level and stopped there, so `parcel` and `building` went on quietly
# accumulating spellings nothing read — thirty pages and twelve of them by the
# time anyone counted, including `parcel.planning_name`, the very synonym the
# comment above records as migrated. A sub-key is worse than a stray top-level
# one, not better: the block around it renders, so the page looks complete
# while the fact sits in it unread.
#
# Both blocks come from the assessor's roll, so almost every key here is a
# column of it under the name this site gives it (`lot_area` → `lot_area_sqft`)
# — add one only when `seed_pages.py` reads it, the way the renderer learned
# `building.site_before` and `building.former_address`. The roll's own column
# names are not these names: `construction_type` is `construction_type_code`
# here, and the assessed values and the sale date are `assessment`'s, not the
# parcel's.
PARCEL_KEYS = frozenset({
    # Structure, as the roll measures it.
    "year_built", "units", "stories", "rooms", "bathrooms", "bedrooms",
    "building_area_sqft", "basement_area_sqft", "construction_type_code",
    # The lot.
    "lot_area_sqft", "lot_depth_ft", "lot_frontage_ft", "zoning",
    # Classification and where the roll files the parcel.
    "use", "property_class", "supervisor_district", "assessor_neighborhood",
    "analysis_neighborhood", "property_location_raw",
    # How far to trust the figures above: a zero storey count that is a data
    # gap, a lot area that is one of two the building stands on. It closes the
    # timeline with the page's other caveats.
    "note",
})

# `building` is what a source says about the building itself, where the roll
# and the city's datasets don't reach: a name, who designed and put it up, an
# address or a site it no longer has. A dated event is never here — that is
# `historical_record`, on the one timeline (see REFERENCE.md).
BUILDING_KEYS = frozenset({
    "name", "former_name", "architect", "architect_note", "builder",
    "builder_note", "developer", "first_owner", "style", "subdivision",
    "completed", "cost_usd",
    # Where the building or its address used to be, which is identity rather
    # than a dated event: `relocated_from` is a building that moved,
    # `former_address` an address that did, `site_before` what stood here
    # before this building.
    "relocated_from", "former_address", "site_before",
    # A disagreement in the record, stated and left unadjudicated.
    "completed_conflict", "conflict",
    # The source ids this block rests on, each also in `sources`.
    "sources",
})

# Site icons. `shared/icon.svg` is the source of truth for the mark; the raster
# files are derived from it. Every page carries these, the way it carries the
# shared stylesheet — `validate.py` enforces it.
ICON_LINKS = """  <link rel="icon" href="/favicon.ico" sizes="32x32">
  <link rel="icon" href="/shared/icon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="manifest" href="/shared/site.webmanifest">"""

# The stylesheet link carries the file's content hash so a CSS change busts
# the CDN cache on the next deploy. Keep the hash short; it only needs to change
# when the file does.
#
# Only a page the build writes whole carries the hash. A committed page — the
# homepage, the city index, the neighborhood hubs — carries CSS_SOURCE_LINK,
# with no hash, and `build_site.py --stage` stamps it into the published copy.
# A hash in a tracked file changes with every CSS edit, so any two branches
# that touched site.css used to conflict on 46 files neither meant to change.
_CSS_HASH = hashlib.md5((ROOT / "shared" / "site.css").read_bytes()).hexdigest()[:8]
CSS_LINK = f'  <link rel="stylesheet" href="/shared/site.css?v={_CSS_HASH}">'
CSS_SOURCE_LINK = '  <link rel="stylesheet" href="/shared/site.css">'
HUGEICONS_LINK = '  <link rel="stylesheet" href="https://use.hugeicons.com/font/icons.css">'

# Breadcrumb divider. Rendered as its own unlinked element so the chevron is
# not inside the adjacent <a>.
CRUMB_SEP = '<span class="crumb-sep" aria-hidden="true">›</span>'

# An alternative neighborhood designation, per neighborhood directory —
# appended to the `.sub` after the address or building type. The Castro's is
# required by san-francisco/castro/AGENTS.md — it is what tells a reader that
# "Castro" and "Eureka Valley" name the same place.
AREA_SUB = {("san-francisco", "castro"): "Eureka Valley"}

# An analysis neighborhood can contain streets this site files under a
# different neighborhood directory; seeding those streets under the analysis
# neighborhood would file them twice. None do now: Corbett Heights, which was
# kept apart from Castro/Upper Market, is filed by the city's lines like
# everything else, with `sub_area` naming it on its pages.
AREA_EXCLUDE_STREETS: dict = {}

# Datasets, per DATA-SOURCES.md.
DS_EAS = "3mea-di5p"
DS_ROLL = "wv5m-vpq2"
DS_PERMITS = "i98e-djp9"
DS_HISTORIC = "3tsw-4idn"
DS_DISTRICTS = "63x5-g3m4"
DS_RPD_PROPERTIES = "gtr9-ntp6"
DS_RPD_FACILITIES = "ib5c-xgwu"


# --------------------------------------------------------------------------
# Socrata
#
# These datasets are big and their text columns are unindexed, so a bulk export
# ("give me every 2025 roll row in this neighborhood") reliably times out. What
# works is many small queries keyed on an indexed column — parcel number, APN,
# block — so every request returns well under a megabyte. Results are cached
# under .cache/, and each keyed fetch checkpoints after every batch so an
# interrupted run resumes instead of starting over.
# --------------------------------------------------------------------------
ROLL_SELECT = ",".join((
    "parcel_number", "block", "lot", "closed_roll_year", "year_property_built",
    "use_definition", "property_class_code_definition", "number_of_units",
    "number_of_rooms", "number_of_stories", "number_of_bathrooms", "number_of_bedrooms",
    "construction_type", "lot_area", "property_area", "basement_area", "lot_depth",
    "lot_frontage", "zoning_code", "assessed_land_value", "assessed_improvement_value",
    "assessed_fixtures_value", "current_sales_date", "property_location",
    "assessor_neighborhood", "analysis_neighborhood", "supervisor_district"))
HISTORIC_SELECT = ",".join((
    "apn", "ceqacode", "ceqacodea10a11", "ceqacodereason", "yearbuilt", "name",
    "lowstnum", "highstnum"))
PERMIT_SELECT = ",".join((
    "permit_number", "permit_type_definition", "status", "status_date", "filed_date",
    "permit_creation_date", "estimated_cost", "revised_cost", "description",
    "block", "lot", "street_number", "street_name", "street_suffix", "location",
    "unit", "unit_suffix"))
DISTRICT_SELECT = "name_1,cr,nr,a10,a11,pos_1,description,the_geom"


def api_get(dataset: str, params: dict, timeout: int = 120, budget: int = 300,
            tries: int = 6) -> list:
    """One query, with a *total* time budget.

    Socrata sometimes accepts a request and then dribbles the body out over many
    minutes. urllib's timeout is per-read, so it never fires on a trickle and the
    fetch hangs forever. Reading in chunks against a wall-clock deadline turns
    that into an ordinary retryable failure.
    """
    # DataSF moved to data.sf.gov. The old host still 301s a bare `?$limit=`,
    # but its edge answers 403 to anything carrying a `$select` or `$where` —
    # i.e. every query this script makes. Fetch from the new host; the citation
    # URLs written into data.json are a separate migration.
    url = f"https://data.sf.gov/resource/{dataset}.json?" + urllib.parse.urlencode(params)
    for attempt in range(tries):
        try:
            deadline = time.time() + budget
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA),
                                        timeout=timeout) as r:
                buf = bytearray()
                while True:
                    if time.time() > deadline:
                        raise TimeoutError(
                            f"response still arriving after {budget}s ({len(buf)} bytes)")
                    chunk = r.read(65536)
                    if not chunk:
                        break
                    buf.extend(chunk)
            return json.loads(bytes(buf))
        except Exception as exc:  # noqa: BLE001 — any transport error is worth a retry
            if attempt == tries - 1:
                raise
            # Repeated failures here mean the API is rate-limiting us, and the
            # only useful response is to slow down properly — a short retry just
            # spends the next slot on another rejection.
            wait = (10, 30, 60, 120, 180)[min(attempt, 4)]
            print(f"    retry {attempt + 1}/{tries - 1} in {wait}s: {exc}",
                  file=sys.stderr, flush=True)
            time.sleep(wait)
    return []


def _quote_list(keys) -> str:
    return ",".join("'" + str(k).replace("'", "''") + "'" for k in keys)


def fetch_paged(name: str, dataset: str, select: str = None, where: str = None,
                page: int = 2000, refresh: bool = False) -> list:
    """Page a small dataset front to back."""
    CACHE.mkdir(exist_ok=True)
    path = CACHE / name
    if path.exists() and not refresh:
        return json.loads(path.read_text())
    rows, offset = [], 0
    while True:
        p = {"$order": ":id", "$limit": page, "$offset": offset}
        if select:
            p["$select"] = select
        if where:
            p["$where"] = where
        got = api_get(dataset, p)
        rows.extend(got)
        print(f"  {name}: {len(rows)} rows", file=sys.stderr, flush=True)
        if len(got) < page:
            break
        offset += page
    path.write_text(json.dumps(rows))
    return rows


def fetch_keyed(name: str, dataset: str, field: str, keys, select: str = None,
                where: str = None, chunk: int = 200, page: int = None,
                refresh: bool = False) -> list:
    """Fetch rows for a list of key values, a chunk at a time, resumably.

    `page` additionally pages *within* a chunk, for keys whose result set is
    too big to come back in one response (a downtown block's permits).
    """
    CACHE.mkdir(exist_ok=True)
    path, part = CACHE / name, CACHE / (name + ".partial")
    if path.exists() and not refresh:
        return json.loads(path.read_text())
    done: set = set()
    rows: list = []
    if part.exists() and not refresh:
        state = json.loads(part.read_text())
        done, rows = set(state["done"]), state["rows"]
        print(f"  {name}: resuming — {len(done)} key(s) already fetched",
              file=sys.stderr, flush=True)
    todo = [k for k in keys if k not in done]
    batches = [todo[i:i + chunk] for i in range(0, len(todo), chunk)]
    for i, batch in enumerate(batches, 1):
        clause = f"{field} in ({_quote_list(batch)})"
        print(f"  {name}: batch {i}/{len(batches)} ({len(batch)} keys)…",
              file=sys.stderr, flush=True)
        started, offset = time.time(), 0
        while True:
            p = {"$where": f"{where} AND {clause}" if where else clause,
                 "$limit": page or 50000, "$offset": offset, "$order": ":id"}
            if select:
                p["$select"] = select
            got = api_get(dataset, p)
            rows.extend(got)
            if not page or len(got) < page:
                break
            offset += page
            print(f"    …{offset} rows for this key so far", file=sys.stderr, flush=True)
        done.update(batch)
        part.write_text(json.dumps({"done": sorted(done), "rows": rows}))
        print(f"  {name}: batch {i}/{len(batches)} done in {time.time() - started:.0f}s "
              f"— {len(rows)} rows total", file=sys.stderr, flush=True)
        time.sleep(3)  # be a polite client; the API throttles hard when pushed
    path.write_text(json.dumps(rows))
    # `keys` can be empty — a neighborhood name that matches no EAS row, say —
    # in which case no batch ran and no `.partial` was ever written. Cleaning up
    # a file that was never created is not an error.
    part.unlink(missing_ok=True)
    return rows


def nkey(neighborhood: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", neighborhood.lower()).strip("-")


def load_base(neighborhood: str, refresh: bool = False) -> dict:
    """Addresses, assessor roll, historic status and district polygons."""
    key = nkey(neighborhood)
    eas = fetch_paged(f"eas__{key}.json", DS_EAS, where=f"nhood='{neighborhood}'",
                      page=2000, refresh=refresh)
    parcels = sorted({r["parcel_number"] for r in eas if r.get("parcel_number")})
    roll_year = int(api_get(DS_ROLL, {"$select": "max(closed_roll_year)"})[0]
                    ["max_closed_roll_year"])
    roll = fetch_keyed(f"roll{roll_year}__{key}.json", DS_ROLL, "parcel_number", parcels,
                       select=ROLL_SELECT, where=f"closed_roll_year={roll_year}",
                       chunk=200, refresh=refresh)
    historic = fetch_keyed(f"historic__{key}.json", DS_HISTORIC, "apn", parcels,
                           select=HISTORIC_SELECT, chunk=400, refresh=refresh)
    districts = fetch_paged("districts.json", DS_DISTRICTS, select=DISTRICT_SELECT,
                            page=25, refresh=refresh)
    return {"eas": eas, "roll": roll, "roll_year": roll_year,
            "historic": historic, "districts": districts}


def load_permits(neighborhood: str, blocks, refresh: bool = False) -> list:
    """Permits for the given blocks, one block per request.

    Permit volume per block varies by an order of magnitude — a quiet
    residential block has a few hundred, a Market Street block has thousands —
    so batching blocks makes the worst request unpredictably large and it times
    out. One block at a time is more requests but every one of them lands.
    """
    return fetch_keyed(f"permits__{nkey(neighborhood)}.json", DS_PERMITS, "block",
                       sorted(blocks), select=PERMIT_SELECT, chunk=1, page=1500,
                       refresh=refresh)


# --------------------------------------------------------------------------
# Geometry — point in polygon, for naming the historic district
# --------------------------------------------------------------------------
def _in_ring(x: float, y: float, ring: list) -> bool:
    inside = False
    n = len(ring)
    for i in range(n):
        x1, y1 = ring[i][0], ring[i][1]
        x2, y2 = ring[(i + 1) % n][0], ring[(i + 1) % n][1]
        if (y1 > y) != (y2 > y):
            if x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
                inside = not inside
    return inside


def _in_geom(x: float, y: float, geom: dict = None) -> bool:
    if not geom:
        return False
    polys = geom["coordinates"] if geom.get("type") == "MultiPolygon" else [geom["coordinates"]]
    for poly in polys:
        if poly and _in_ring(x, y, poly[0]) and not any(_in_ring(x, y, h) for h in poly[1:]):
            return True
    return False


def _bbox(geom: dict = None):
    """Cheap reject box for a district — every parcel is tested against every
    district, and almost all of them miss."""
    if not geom:
        return None
    polys = geom["coordinates"] if geom.get("type") == "MultiPolygon" else [geom["coordinates"]]
    xs, ys = [], []
    for poly in polys:
        for ring in poly:
            for pt in ring:
                xs.append(pt[0])
                ys.append(pt[1])
    return (min(xs), min(ys), max(xs), max(ys)) if xs else None


def districts_at(lng: float, lat: float, districts: list) -> list:
    hits = []
    for d in districts:
        if "_bbox" not in d:
            d["_bbox"] = _bbox(d.get("the_geom"))
        box = d["_bbox"]
        if not box or not (box[0] <= lng <= box[2] and box[1] <= lat <= box[3]):
            continue
        if _in_geom(lng, lat, d.get("the_geom")):
            hits.append(d)
    return hits


REGISTER_RANK = {"Listed": 2, "Eligible": 1}


def _stronger(a: str = None, b: str = None) -> str:
    return a if REGISTER_RANK.get(a, 0) >= REGISTER_RANK.get(b, 0) else b


def merge_districts(hits: list) -> list:
    """Collapse a point's district hits into one entry per district name.

    The dataset holds several rows for some districts — Duboce Park has one row
    carrying its Article 10 designation and another carrying its California
    Register eligibility, over the same ground. Reading whichever came first
    would report "no local landmark protection" for a parcel that is in fact in
    an Article 10 district, so take the strongest status across the rows.
    """
    merged: dict = {}
    for h in hits:
        name = h.get("name_1")
        if not name:
            continue
        e = merged.setdefault(name, {"name": name, "cr": None, "nr": None,
                                     "a10": False, "a11": False, "pos": None})
        e["cr"] = _stronger(e["cr"], h.get("cr"))
        e["nr"] = _stronger(e["nr"], h.get("nr"))
        e["a10"] = e["a10"] or h.get("a10") == "Listed"
        e["a11"] = e["a11"] or h.get("a11") == "Listed"
        e["pos"] = e["pos"] or h.get("pos_1")
    # A district that confers local landmark protection leads.
    return sorted(merged.values(), key=lambda e: not (e["a10"] or e["a11"]))


# --------------------------------------------------------------------------
# Naming
# --------------------------------------------------------------------------
STREET_TYPE_WORD = {
    "ST": "street", "AVE": "avenue", "BLVD": "boulevard", "WAY": "way", "CT": "court",
    "TER": "terrace", "PL": "place", "DR": "drive", "LN": "lane", "ALY": "alley",
    "RD": "road", "HWY": "highway", "STWY": "stairway", "WALK": "walk", "PARK": "park",
    "CIR": "circle", "PLZ": "plaza", "ROW": "row", "PATH": "path", "STPS": "steps",
}
# DBI abbreviates street types differently from EAS — EAS writes AVE/CIR/TER/WAY,
# DBI writes Av/Cr/Tr/Wy — so the two can only be compared through a shared
# token. Mapping DBI's spelling onto the same words `STREET_TYPE_WORD` already
# uses for EAS gives that token without a second parallel vocabulary to keep in
# step. Both vocabularies were read off the live datasets; DBI's tail (Sq, Cg,
# So, No) has no EAS counterpart, and `type_key` leaves those as themselves.
PERMIT_TYPE_WORD = {
    "ST": "street", "AV": "avenue", "BL": "boulevard", "DR": "drive", "WY": "way",
    "TR": "terrace", "CT": "court", "PL": "place", "LN": "lane", "HY": "highway",
    "RD": "road", "PZ": "plaza", "CR": "circle", "PK": "park", "AL": "alley",
    "SW": "stairway", "RW": "row", "WK": "walk", "HL": "hill", "PG": "passage",
}
ORDINAL = re.compile(r"^\d+(ST|ND|RD|TH)$", re.I)
# EAS zero-pads the single-digit numbered streets — "03RD", "05TH" — so they
# sort as text. The city doesn't: the street is Third Street, and the directory
# contract wants "3rd-street". Padding survives into a slug and a page title
# unless it is stripped here, which is how "03rd Street" reached a first draft.
PADDED_ORDINAL = re.compile(r"^0+(\d(ST|ND|RD|TH))$", re.I)
# Single-digit numbered streets are spelled out in San Francisco addresses
# ("601 Third Street"); two-digit ones are not ("1010 14th Street").
ORDINAL_WORD = {"1ST": "First", "2ND": "Second", "3RD": "Third", "4TH": "Fourth",
                "5TH": "Fifth", "6TH": "Sixth", "7TH": "Seventh", "8TH": "Eighth",
                "9TH": "Ninth"}

# EAS files street names without their apostrophe — O'Farrell Street is
# "OFARRELL" — and capitalize() can't put it back. These are every name in
# EAS's street list that lost one. research/tools/resolve_eas.py keeps a copy.
APOSTROPHE_NAME = {"OFARRELL": "O'Farrell", "OREILLY": "O'Reilly",
                   "OSHAUGHNESSY": "O'Shaughnessy"}


def unpad(token: str) -> str:
    m = PADDED_ORDINAL.match(token or "")
    return m.group(1) if m else token


def type_key(stype: str, permit: bool = False) -> str:
    """One street type, in a spelling EAS and DBI can be compared in.

    Returns "" for a missing type. `attach_permits` treats that as a wildcard on
    the permit side — 15,982 DBI rows carry an address with no suffix at all,
    and a handful of streets (Broadway, The Embarcadero) genuinely have none —
    so an absent suffix must not be read as evidence of a *different* street.
    """
    raw = (stype or "").strip().upper()
    if not raw:
        return ""
    table = PERMIT_TYPE_WORD if permit else STREET_TYPE_WORD
    return table.get(raw, raw)


def street_slug(name: str, stype: str) -> str | None:
    # A few streets have no type at all — EAS files South Park with an empty
    # `street_type`, because the street is called South Park and nothing else.
    # An unrecognized type is still a reason to skip the row; a missing one is
    # not, and treating them the same drops every address on such a street.
    word = "" if not (stype or "").strip() else STREET_TYPE_WORD.get(stype.upper())
    if word is None:
        return None
    name = " ".join(unpad(t) for t in (name or "").split())
    base = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    if not base:
        return None
    return f"{base}-{word}" if word else base


def street_display(name: str, stype: str) -> str:
    word = STREET_TYPE_WORD.get((stype or "").upper(), (stype or "").lower())
    parts = []
    for token in (name or "").split():
        token = unpad(token)
        spelled = ORDINAL_WORD.get(token.upper()) or APOSTROPHE_NAME.get(token.upper())
        if spelled:
            parts.append(spelled)
        else:
            parts.append(token.lower() if ORDINAL.match(token) else token.capitalize())
    return (" ".join(parts) + " " + word.capitalize()).strip()


def alias_display(addr: str) -> str:
    """Render one `also_addressed` string the way the page renders its own street.

    EAS stores these whole — "2071 03RD ST" — so titlecasing them yields
    "2071 03Rd St". Split off the number and hand the rest to `street_display`,
    which unpads the ordinal and spells it: "2071 Third Street".

    A researcher who added an alias by hand wrote it in display form already
    ("216 Beale Street"); anything not in EAS's all-caps spelling is left as it
    stands rather than round-tripped through a parse it was never in.
    """
    number, _, rest = (addr or "").strip().partition(" ")
    if not rest or rest != rest.upper():
        return addr
    tokens = rest.split()
    stype = tokens[-1] if len(tokens) > 1 and tokens[-1] in STREET_TYPE_WORD else ""
    name = " ".join(tokens[:-1] if stype else tokens)
    return f"{number} {street_display(name, stype)}".strip()


def num_key(n: str):
    m = re.match(r"^(\d+)([A-Za-z]?)$", n or "")
    return (int(m.group(1)), m.group(2)) if m else (10 ** 9, n or "")


# --------------------------------------------------------------------------
# Value mapping — roll codes to the words a page shows
# --------------------------------------------------------------------------
def num(v, default=None):
    if v in (None, ""):
        return default
    try:
        f = float(v)
    except (TypeError, ValueError):
        return default
    return int(f) if f == int(f) else f


UNIT_WORD = {2: "Two", 3: "Three", 4: "Four"}


def article_for(year, phrase: str) -> str:
    """"an 1897 house" but "a 1901 house" — the article follows how the year is
    said aloud, and only the 1800s begin with a vowel sound."""
    if year:
        return "an" if str(year).startswith("18") else "a"
    return "an" if phrase[:1].lower() in "aeiou" else "a"


def dwelling_units(p: dict) -> int | None:
    """The unit count a building's type may state. A building divided into
    airspace parcels (`condo_view`) counts parcels, not homes: 78 Haight
    Street's two lots hold sixty-four flats."""
    return None if p.get("airspace") else p.get("units")


def building_type(pclass: str, units: int | None) -> str:
    """A short building-type phrase for the identity tag."""
    c = (pclass or "").lower()
    u = units or 0
    if "dwelling" in c and "2 dwellings" not in c and "apt" not in c:
        return "Single-family house"
    if "2 dwellings on 1 parcel" in c:
        return "Two dwellings on one parcel"
    if "town house" in c:
        return "Town house"
    if "flat & store" in c:
        return f"{u}-unit building with a ground-floor store" if u else \
            "Building with a ground-floor store"
    if "1 flat & 1 apt" in c:
        return "Flat and apartment building on one parcel"
    if "flats & duplex" in c:
        return f"{UNIT_WORD[u]}-flat" if u in UNIT_WORD else (
            f"{u}-unit flats building" if u else "Flats building")
    if "tic" in c:
        return f"{u}-unit TIC building" if u else "TIC building"
    if "apartment" in c and "store" in c:
        return f"{u}-unit apartment building with a ground-floor store" if u else \
            "Apartment building with a ground-floor store"
    if "apartment" in c or "apt" in c:
        return f"{u}-unit apartment building" if u else "Apartment building"
    commercial = commercial_type(c)
    if commercial:
        return commercial
    # A condominium building's page counts its unit parcels (`condo_view`).
    if "condominium" in c and u > 1:
        return f"{u}-unit condominium building"
    # Unrecognized class code — say only what the unit count supports, since a
    # parcel here may be commercial as easily as residential.
    return f"{u}-unit building" if u > 1 else "Building"


# The HugeIcons glyph that stands for each building type beside a name-headed
# page's `<h1>`, where the type would otherwise be a tag repeating the name
# ("Castro Theater" needs no "Theater" chip). Keyed on `building_type`'s phrase
# so the two cannot drift; the phrases that carry a unit count are matched by
# the words around it.
TYPE_ICON = {
    "Single-family house": "hgi-house-03",
    "Two dwellings on one parcel": "hgi-house-02",
    "Town house": "hgi-house-01",
    "Flat and apartment building on one parcel": "hgi-real-estate-01",
    "Office building with ground-floor retail": "hgi-office",
    "Office condominium": "hgi-office",
    "Office building": "hgi-office",
    "Hotel": "hgi-hotel-bell",
    "Shopping center": "hgi-shopping-bag-02",
    "Department store": "hgi-trolley-01",
    "Bank building": "hgi-bank",
    "School building": "hgi-school",
    "Church": "hgi-church",
    "Theater": "hgi-theater",
    "Restaurant building": "hgi-cafe",
    "Warehouse": "hgi-warehouse",
    "Garage": "hgi-car-parking-01",
    "Assessor class: parking lot": "hgi-parking-area-circle",
    "Assessor class: vacant lot": "hgi-tree-02",
    "Store building": "hgi-store-01",
    "Industrial building": "hgi-factory",
}


def page_type(rec: dict) -> str:
    """What the page is, for its hero, its hook and its glyph: the building
    type off the assessor's class — or, on a parcel that is wholly one park or
    plaza (`parcel_place`), what kind of place it is. The roll calls Alta Plaza
    Park a vacant lot; the page says what a reader finds there."""
    place = parcel_place(rec)
    if place:
        return place_type_label({"type": place[2]})
    p = rec.get("parcel", {})
    return building_type(p.get("property_class"), dwelling_units(p))


def building_icon(btype: str) -> str:
    """The `TYPE_ICON` glyph for a `building_type` phrase."""
    if btype in TYPE_ICON:
        return TYPE_ICON[btype]
    # A park-headed page (`page_type`) takes the vacant lot's tree: it is
    # the same land, now called what it is.
    if btype in {place_type_label({"type": t}) for _p, _n, t, _a in place_index()}:
        return TYPE_ICON["Assessor class: vacant lot"]
    if "apartment building" in btype.lower():
        return "hgi-building-02"
    if "ground-floor store" in btype:
        return "hgi-apartment"
    if "flat" in btype.lower() or "TIC" in btype:
        return "hgi-duplex"
    return "hgi-building-02"


def commercial_type(c: str) -> str | None:
    """The same phrase for the non-residential classes on the assessor's roll.

    Downtown parcels are offices, hotels, garages and department stores, and the
    residential ladder above has nothing to say about them — without this every
    office tower would be tagged "Residential building".
    """
    if "office" in c and "retail" in c:
        return "Office building with ground-floor retail"
    if "office" in c and "condominium" in c:
        return "Office condominium"
    if "office" in c:
        return "Office building"
    if "hotel" in c or "motel" in c:
        return "Hotel"
    if "shopping center" in c:
        return "Shopping center"
    if "department store" in c:
        return "Department store"
    if "bank" in c:
        return "Bank building"
    if "school" in c:
        return "School building"
    if "church" in c:
        return "Church"
    if "theater" in c or "theatre" in c:
        return "Theater"
    if "restaurant" in c:
        return "Restaurant building"
    if "warehouse" in c:
        return "Warehouse"
    if "garage" in c:
        return "Garage"
    # Say whose word this is. The roll classes a parcel carrying a park rather
    # than a building as a vacant lot — Redwood Park and Empire Park both read
    # that way — and an unqualified "Vacant lot" tag would tell a reader the
    # site is empty, which is the opposite of true.
    if "parking lot" in c:
        return "Assessor class: parking lot"
    if "vacant lot" in c:
        return "Assessor class: vacant lot"
    if "store" in c:
        return "Store building"
    if "industrial" in c or "light indust" in c:
        return "Industrial building"
    return None


ZONING = {"RH1": "RH-1", "RH2": "RH-2", "RH3": "RH-3", "RH4": "RH-4",
          "RM1": "RM-1", "RM2": "RM-2", "RM3": "RM-3", "RM4": "RM-4",
          "RC3": "RC-3", "RC4": "RC-4", "NC1": "NC-1", "NC2": "NC-2", "NC3": "NC-3",
          "RH2RH3": "RH-2 / RH-3", "RH1D": "RH-1(D)", "RH1S": "RH-1(S)"}

CEQA_LABEL = {"A": "historic resource", "A*": "historic resource in a district",
              "B": "unevaluated", "C": "not a historical resource"}
# The hero tag's wording for the same codes. B is left out: "unevaluated" says
# nothing about the building, so a B page simply carries no tag.
CEQA_TAG = {"A": "Historic resource", "C": "Not a historic resource"}

# Planning's `ceqacodereason` is a comma-separated list of findings, and it
# mixes two different subjects: the district a parcel sits in (which the
# district panel renders) and designations that attach to the building itself.
# Only the second kind belongs in the tags, and without it a landmarked
# building inherits its district's verdict — 573 Castro Street is an Article 10
# landmark inside a district that is only California Register-eligible, so the
# page said its local landmark protection was none.
INDIVIDUAL_DESIGNATION = {
    "Article 10 Individual Landmark": ("hgi-castle-02", "City landmark"),
    # Not a designation: the work program is the Historic Preservation
    # Commission's list of candidates. The data says so — a parcel whose only
    # local finding is the work program stays CEQA "A", never the "A*" that
    # every actually-designated Article 10 landmark carries — so name the
    # program rather than promoting it to a landmark.
    "Article 10 Individual Landmark Work Program":
        ("ic-clock", "Landmark designation work program (Article 10)"),
    "National Register Individual": ("ic-check", "Individually listed on the "
                                                 "National Register"),
    # "Article 11 Individual" is deliberately absent. It is the fourth
    # individual token in the field and it is not settled enough to state as a
    # tag: 78 of the 118 pages carrying it already render a concrete Article 11
    # rating in their survey panel, and 12 of those ratings are Category V
    # — unrated — which no wording of "individually rated" survives. Naming the
    # rating is a survey question, and `historic_survey` already answers it
    # where a survey has been read onto the page.
}


def individual_designations(rec: dict) -> list:
    """(icon, label) for each building-level designation in `historic_status`.

    Matched token by token, never as a substring: "Article 10 Individual
    Landmark Work Program" contains "Article 10 Individual Landmark" and means
    the opposite of it.
    """
    reason = ((rec.get("historic_status") or {}).get("reason") or "")
    return [INDIVIDUAL_DESIGNATION[t] for t in
            (x.strip() for x in reason.split(","))
            if t in INDIVIDUAL_DESIGNATION]


def landmark_tags(rec: dict) -> list:
    """`individual_designations`, with the city landmark's number on its tag.

    "City landmark #100" is the whole designation in one tag: the number is the
    landmark's own identifier, so it was an "At a glance" row beside a tag that
    already said "City landmark". `city_landmark` is read even where
    `historic_status` doesn't carry the token — a page whose research recorded
    the designation is a landmark whatever Planning's field says.
    """
    out = individual_designations(rec)
    cl = rec.get("city_landmark") or {}
    if not cl.get("name"):
        return out
    label = f"City landmark #{cl['number']}" if cl.get("number") else "City landmark"
    i = next((n for n, (_, t) in enumerate(out) if t == "City landmark"), None)
    if i is None:
        out.insert(0, ("hgi-castle-02", label))
    else:
        out[i] = (out[i][0], label)
    return out


def register_status(v: str = None) -> str:
    """State register status precisely — "eligible" is not "listed"."""
    return {"Listed": "Listed", "Eligible": "Eligible (not listed)"}.get(v, "Not listed")

CONSTRUCTION = {"D": "Wood frame", "WOO": "Wood frame"}

PILL = {  # DBI status -> (css class, icon, word, muted item?)
    "complete": ("pill-ok", "ic-check", "Complete", False),
    "issued": ("pill-warn", "ic-clock", "Issued", False),
    "filed": ("pill-warn", "ic-clock", "Filed", False),
    "filing": ("pill-warn", "ic-clock", "Filing", False),
    "approved": ("pill-warn", "ic-clock", "Approved", False),
    "reinstated": ("pill-warn", "ic-clock", "Reinstated", False),
    "expired": ("pill-muted", "ic-help", "Expired", True),
    "cancelled": ("pill-muted", "ic-help", "Cancelled", True),
    "withdrawn": ("pill-muted", "ic-help", "Withdrawn", True),
    "suspend": ("pill-muted", "ic-help", "Suspended", True),
    "disapproved": ("pill-muted", "ic-help", "Disapproved", True),
    "revoked": ("pill-muted", "ic-help", "Revoked", True),
}
# A permit the city never let happen is not a thing that happened here. Expired
# and cancelled filings were a quarter of every item on the rail (35,698 of
# 156,000), each one costing a reader a date, a status and a sentence to learn
# that nothing was built — so the timeline drops them and the line under the
# rail counts them (issue #285). The other dead statuses stay: `withdrawn`,
# `suspend`, `disapproved` and `revoked` are 2,000 filings across the corpus,
# rare enough to be interesting when one appears.
PERMIT_OMIT = {"expired", "cancelled"}
# `complete` is the status of 87,892 of the permits on file — more than half of
# them — and a badge every second item wears tells a reader nothing. The pill
# lane is for the exception: issued, filed, withdrawn. A finished permit says so
# by having no badge at all.
PILL_IMPLIED = {"complete"}
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MONTHS_LONG = ["January", "February", "March", "April", "May", "June", "July",
               "August", "September", "October", "November", "December"]


def ymd(v: str | None) -> str | None:
    return v[:10] if v else None


def month_year(iso: str | None) -> str:
    if not iso:
        return ""
    y, m = int(iso[:4]), int(iso[5:7])
    return f"{MONTHS[m - 1]} {y}"


def long_date(iso: str | None) -> str:
    if not iso:
        return ""
    y, m, d = int(iso[:4]), int(iso[5:7]), int(iso[8:10])
    return f"{MONTHS_LONG[m - 1]} {d}, {y}"


MONTH_NUM = {m.lower(): i + 1 for i, m in enumerate(MONTHS)}
MONTH_NUM.update({m.lower(): i + 1 for i, m in enumerate(MONTHS_LONG)})


def date_key(when: str | None) -> tuple:
    """Sort key for one timeline date, oldest first.

    A page's single timeline mixes city records, which carry an ISO date, with
    historical ones, which carry whatever the source knew: a bare year, a
    decade ("1930s"), a span ("1890–1900"), a hedge ("circa 1885", "pre-1906").
    So this reads a year, then a month and day if they're there, and orders on
    what it found: within a year, the vaguer entry comes first ("1906" before
    "Apr 1906"), and a "pre-"/"before" hedge comes before that. Anything with
    no year at all sorts last rather than silently landing in antiquity.
    """
    s = (when or "").strip()
    if not s:
        return (9999, 99, 99)
    m = re.match(r"(\d{4})-(\d{2})(?:-(\d{2}))?$", s)
    if m:
        return (int(m[1]), int(m[2]), int(m[3] or 0))
    year = re.search(r"\b(1[6-9]\d{2}|20\d{2})", s)
    if not year:
        return (9999, 99, 99)
    if re.search(r"\bpre-|\bbefore\b", s, re.I):
        return (int(year[1]), -1, -1)
    month = next((MONTH_NUM[w.lower()] for w in re.findall(r"[A-Za-z]{3,9}", s)
                  if w.lower() in MONTH_NUM), 0)
    day = re.search(r"\b(\d{1,2})(?:st|nd|rd|th)?,", s) or (
        month and re.search(r"\b(\d{1,2})\s+[A-Za-z]{3,9}", s))
    return (int(year[1]), month, int(day[1]) if day else 0)


def cost_tier(amount: float) -> int:
    return 1 if amount < 5000 else (2 if amount <= 25000 else 3)


TIER_LABEL = {1: "Estimated cost under $5,000",
              2: "Estimated cost $5,000 to $25,000",
              3: "Estimated cost over $25,000"}


# --------------------------------------------------------------------------
# Permit descriptions
# --------------------------------------------------------------------------
# Only unambiguous, high-frequency DBI shorthand is expanded. The raw string
# stays in data.json, so a term left un-expanded is a readability miss, never a
# factual error — whereas guessing at an ambiguous abbreviation would be one.
ABBREV = [
    (r"\(n\)", "new"), (r"\(e\)", "existing"),
    (r"\bw/o\b", "without"), (r"\bw/", "with "),
    (r"\bextg\b|\bexstg\b|\bexst\b|\bexstng\b|\bexising\b", "existing"),
    (r"\bbldgs\b", "buildings"), (r"\bbldg\b", "building"),
    (r"\brepl\b|\breplc\b|\brplc\b", "replace"),
    (r"\brenov\b", "renovate"), (r"\baddn\b|\baddtn\b", "addition"),
    (r"\bfnd\b|\bfndn\b|\bfoundtn\b", "foundation"),
    (r"\bkitch\b|\bktchn\b", "kitchen"),
    (r"\bbthrm\b|\bbthrms\b|\bbthrmn\b", "bathroom"),
    (r"\belec\b|\belect\b|\belectr\b", "electrical"),
    (r"\bplmb\b|\bplbg\b|\bplmbg\b", "plumbing"),
    (r"\bmech\b", "mechanical"), (r"\bstrl\b|\bstructl\b", "structural"),
    (r"\bfxtrs\b", "fixtures"), (r"\bfxtr\b", "fixture"),
    (r"\blght\b|\blgt\b", "light"),
    (r"\bwndw\b|\bwdw\b", "window"), (r"\bwndws\b|\bwdws\b", "windows"),
    (r"\bflr\b", "floor"), (r"\bflrs\b", "floors"),
    (r"\bextr\b", "exterior"), (r"\bdemo\b", "demolition"),
    (r"\bre-?\s?roof(ing)?\b", "reroofing"),
    (r"\bsq\.?\s?ft\.?\b|\bsf\b", "sq ft"),
    (r"\bpa\s*#\s*", "permit application "),
    (r"\bpa\s+(?=\d{6,})", "permit application "),
    (r"\bdryrot\b", "dry rot"),
]


# DBI permit text sometimes names the owner, applicant, architect or contractor.
# The privacy rules in AGENTS.md bar all of those from a page, so the names are
# stripped before anything is written — they never reach data.json. The list
# lives in scripts/permit_redactions.json so it is reviewable in a diff.
REDACTIONS_PATH = ROOT / "scripts" / "permit_redactions.json"


def _load_redactions() -> list:
    if not REDACTIONS_PATH.exists():
        return []
    out = []
    for name in json.loads(REDACTIONS_PATH.read_text()).get("names", []):
        name = name.strip()
        if not name:
            continue
        body = re.escape(name).replace(r"\ ", r"\s+")
        # `\b` only means anything next to a word character. A name ending in a
        # period ("clear channel outdoor inc.") would never match with one.
        left = r"\b" if name[0].isalnum() else ""
        right = r"\b" if name[-1].isalnum() else ""
        out.append(re.compile(left + body + right, re.I))
    return out


REDACTIONS = _load_redactions()


# Permit text often pins work to a specific apartment ("apt 2:", "unit #3",
# "units 149, 151 and 153"). AGENTS.md bars apartment-level detail that points
# at who lives where, and the hand-authored pages genericize it, so the seeder
# does too: the number of units survives, the identifiers don't.
# One numbered designator: "4", "12a", "502a", "1/2", "457 1/2".
_UNIT_NUM = r"\d+(?:\s*/\s*\d+)?[a-z]?(?:\s+\d+\s*/\s*\d+)?\b"
# DBI letters units as often as it numbers them ("unit a:", "apt #c"), and a
# bare letter is a far more dangerous thing to match than a digit — one-letter
# English words and DBI's slashed abbreviations wear the same shape. So the
# letter form is deliberately narrow, and every narrowing is something the
# corpus actually contains:
#   * only "a" through "h", the range these letters run in. Past it lie
#     "units w/ garage" (with), "unit. n/a", "unit. u factor", "unit #s: 143",
#     "unit r-3" (occupancy class) — all abbreviation, none a designator.
#   * never glued to the keyword, so "unite" and "unita" aren't read as
#     "unit e" and "unit a" (the lookbehind is what enforces the gap, since
#     the "#" and whitespace between keyword and designator are optional).
#   * never before "/", where a leading letter is half of an abbreviation
#     pair: "hvac units. f/s sep permit", "a/c". Deeper into a list that
#     ambiguity is gone, so "unit a & b/remove kitchen" keeps its "b".
_UNIT_LETTER = r"(?<![a-z])[a-h]\b(?!/)"
_UNIT_LETTER_MORE = r"(?<![a-z])[a-h]\b"
# DBI also numbers a unit within a lettered building or wing ("unit#c3",
# "unit#c4", "unit m305", "apt# m2-203"). A letter glued straight to its own
# digits carries none of _UNIT_LETTER's risk — nothing else writes a bare
# letter immediately against a number — so this form isn't confined to a-h or
# to the separator rules the letter-only run needs. Two shapes glued right
# after it are absorbed rather than left to leak: a single hyphenated number
# ("m2-203" is one designator, not "m2" and a stray "203"), and a further
# slash-separated run after that hyphen ("m2-704/308/303", three units under
# the same wing prefix — undercounted as one below, but nothing is left
# unredacted).
# It still has two collisions of its own, both excluded by what immediately
# follows: an occupancy classification ("2 units r3 structure") and a
# telecom-jargon count ("rrus-12 units w3(n) a2 modules", "w/3 (n)ew") — the
# only two shapes among every keyword-adjacent letter+digit pair in the
# corpus that name something other than a unit.
_UNIT_ALNUM = (r"[a-z]\d+\b(?!\s*(?:structure|occupancy)\b)(?!\s*[(][ne][)])"
               r"(?:-\d+\b)?(?:/\d+\b)*")
_UNIT_DESIG = r"(?:" + _UNIT_NUM + r"|" + _UNIT_ALNUM + r"|" + _UNIT_LETTER_MORE + r")"
# DBI doubles its separators too ("units b,c,& e"), so the run absorbs a pair.
_SEP = r"\s*(?:,\s*&|,\s*and|,|&|and)\s*"
# A run of them after the keyword. The trailing \b matters: without it,
# "unit 2nd flr" matches as unit "2n" and the sentence gets mangled — with it,
# ordinals ("1st", "2nd") and street numbers ("4145 20th st") stay put.
# DBI also writes lists with the separators missing ("units 2, 3 5 & 6",
# "unit 2308 232"), so a bare space continues a numbered run — except before
# "." or "/", which mark a numbered list item ("unit 502a 1. rehabilitate") or
# a floor ("unit #2 3/f only") rather than another unit. A lettered-numbered
# designator joins the same run — it carries the same list and separator
# behavior as a plain number, just not the ambiguity that keeps a bare letter
# out of it — and DBI's building-plus-unit lists mix the two freely enough
# ("units a1, c, d, and f") that a bare letter may join this run too, the same
# way it joins the lettered run below.
_UNIT_TOKEN = r"(?:" + _UNIT_NUM + r"|" + _UNIT_ALNUM + r")"
_NUM_RUN = (_UNIT_TOKEN + r"(?:" + _SEP + r"#?\s*" + _UNIT_TOKEN +
            r"|" + _SEP + r"#?\s*" + _UNIT_LETTER_MORE +
            r"|\s+#?" + _UNIT_TOKEN + r"(?![./]))*")
# A lettered run is stricter on both counts. It needs a separator throughout —
# "unit a b" appears nowhere, while "unit a only" appears everywhere — and a
# number may join it only wearing a "#" ("apts a,b,c,d and #1087"), because
# without one the number after the list is an address: "units a & b, 743 green
# st" is two units on Green Street, not three units.
_LETTER_RUN = (_UNIT_LETTER + r"(?:" + _SEP + r"#?\s*" + _UNIT_LETTER_MORE +
               r"|" + _SEP + r"#\s*" + _UNIT_NUM + r")*")
# DBI also punctuates the "#" itself ("unit #:233", "apt#: 3"), and the colon
# is allowed only there — never straight after the keyword, where "one unit: 1.
# rehabilitate ..." would read its list marker as a designator.
#
# "apt" is already an abbreviation, so a period after it is always part of the
# keyword ("apt.3"). "apartment" and "unit" are spelled out, so a period there
# is a sentence's own, unless it is immediately followed by "#" ("unit.#3") —
# without that guard the rewrite isn't idempotent: "unit 5" becomes "one
# unit", and a second pass over "... one unit. 1 (e) bedroom ..." would read
# the outline number that follows the full stop as a second designator and
# mangle it into "one one unit ..." (#250).
COUNT_WORD = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five",
              6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}
# The keyword itself is never preceded by one of this function's own count
# words either. That combination is never original DBI text — it is this
# same rewrite's own output ("one unit", "two units"), and re-reading it as a
# fresh designator is how "legalized one unit per #2017-0203-8639, one unit"
# (15th Street) became "legalized one one unit ..." and "remodel of five
# units" (Sutter Street) became "remodel of five five units" — both already
# committed, both #250. `re` has no variable-width lookbehind, so this is one
# fixed-width lookbehind per word rather than a single alternation.
_NOT_OWN_COUNT = "".join(
    rf"(?<!\b{w}\s)" for w in COUNT_WORD.values())
UNIT_REF = re.compile(
    _NOT_OWN_COUNT +
    r"\b(?:apts?\.?|(?:apartment|unit)s?(?:\.(?=\s*#))?)"
    r"\s*(?:#\s*:?\s*)?(?:" + _NUM_RUN + r"|" + _LETTER_RUN + r")",
    re.I)


def _generic_unit(m) -> str:
    # Count designators, not digits — "unit 457 1/2" is one unit, not three.
    rest = re.sub(r"^(?:apt|apartment|unit)s?\.?\s*", "", m.group(0), flags=re.I)
    n = len(re.findall(_UNIT_DESIG, rest, re.I))
    return "one unit" if n <= 1 else f"{COUNT_WORD.get(n, n)} units"


def generalize_units(text: str | None) -> str | None:
    return UNIT_REF.sub(_generic_unit, text) if text else text


# In a hotel — and above all in a residential hotel or SRO, where the room is
# the home — a room number is a dwelling identifier exactly as an apartment
# number is, and AGENTS.md bars both. DBI writes them constantly: "repair fire
# damage to room #227 & 204" (240 Jones, the Roosevelt).
#
# The rewrite is confined to parcels the assessor's roll files as a hotel,
# because that gate is what separates a dwelling identifier from a room named
# by its function. Measured over every published data.json, a "room <number>"
# pattern matches 111 pages; on the 55 that are not hotels it is almost
# always a building description a page should keep — "storage room #1 (aka
# media room)" in a Castro house, "exam room #3" in a clinic, "operating rooms
# 1,2,3,4,6" in a hospital, "living room #1 - #3" in a flat. Widening past the
# roll's own classification would rewrite those, so it isn't done here; the
# apartment buildings whose "room #63" really is a dwelling are left for a
# person to decide, one page at a time.
HOTEL_USE = "Commercial Hotel"
# The roll is the first witness, not the only one. It classes 50 Turk and 128
# Eddy as apartment buildings, while the pages themselves carry `building.name`
# "Winston Arms Hotel" and `building.former_name` "The Gotham Lodgings" — a
# fact research put there, and better evidence about what a room is than a
# property class assigned for assessment. So a hotel named on the page counts
# too, and only on a parcel the roll still calls residential: the same word
# inside a *commercial* class is a trade name rather than a building's use
# ("Dohrmann Hotel Supply Co" at 972 Mission, a hotel supplier; "Planters
# Hotel" at 282 2nd, long since offices), and no one lives in either.
#
# Measured over every published page, the widening admits 20 parcels and
# rewrites 3 descriptions, all 3 SRO room numbers. It cannot fire while a page
# is being created, because `building` is hand-authored and a fresh draft has
# none; it fires when an already-named page is seeded again, and until then
# the residue it leaves is what scripts/permit_room_decisions.json is for.
HOTEL_NAME = re.compile(r"\b(?:hotels?|lodgings?|sro|rooming house|residence club)\b", re.I)
RESIDENTIAL_USE = {"Multi-Family Residential", "Single Family Residential"}
#
# A ratio test was measured too and rejected: "more rooms than units, fewer
# baths than units" reads like an SRO and matches 536 pages, but of the 8 with
# a room designator it would have rewritten "front single story rm.#4" in a
# three-unit Castro house and "total 12 toilet rooms & 12 shower rooms" at the
# Dell Apartments to gain one true hotel room. The roll's own unit counts are
# too unreliable to carry a privacy rule.
#
# The narrowings, each one something the hotel corpus actually contains:
#   * a room type named right before the keyword is a room, not a home. Every
#     word here precedes a numbered room somewhere in the DBI export; "bath"
#     is deliberately absent, because inside a hotel "bth rms 201-205" and
#     "bathrms in & adj to rms 120, 220 & 320" number the guest rooms.
ROOM_TYPE_WORD = {
    "bed", "boiler", "break", "breakout", "class", "computer", "conference",
    "dining", "display", "elec", "electrical", "engine", "exam", "fam",
    "family", "furnace", "game", "jacuzzi", "laundry", "liv", "living",
    "locker", "machine", "massage", "mech", "mechanical", "media", "meeting",
    "mud", "music", "office", "operating", "piano", "powder", "pump",
    "purpose", "rest", "sauna", "server", "service", "shower", "steam",
    "stock", "storage", "storge", "study", "studio", "sun", "supply", "tool",
    "training", "treatment", "utility", "wash",
}
#   * a qualifier that says "dwelling" is absorbed into the replacement rather
#     than left in front of it, so "hotel rooms 806 and 807" becomes "two
#     hotel rooms" and not "hotel two rooms".
DWELLING_WORD = {"guest", "guess", "hotel", "sleeping"}
#   * a number that measures is not a number that identifies: "tool room 69 sq
#     ft" is an area, "room 12' x 15'" is a dimension, and a list can run
#     straight into one ("rms 113,114,115,116,117,118, 720 sq ft").
#     The measure may be reached across a decimal fraction, because the number
#     that carries one is being measured rather than named: "undermitted rooms
#     349.8 sf" is an area and "room 7.5 ft to rear yard" a dimension, and
#     _UNIT_NUM stops at the point, which left the lookahead reading ".8 sf"
#     and rewriting both (#273). A decimal that is *not* followed by a measure
#     is left alone, because one institutional numbering scheme really does
#     use it — "room 116.5, 132, 133, 134, 0533.3" at 200 Larkin.
_MEASURE_WORD = r"(?:sqft|sq|sf|s\.\s?f|feet|ft|square)\b"
_NOT_MEASURE = (r"(?!\s*" + _MEASURE_WORD + r")"
                r"(?!\.\d+\s*" + _MEASURE_WORD + r")"
                r"(?!\s*['\"])")
#   * a designator of five digits or more is not a room. Measured over every
#     published description, the numbers DBI writes after a room keyword run
#     one to four digits ("rm 3079" is the longest real one); past that lie
#     its own permit and complaint numbers, which the text references in the
#     same breath — "smoke alarms in each room # 202309164" (1136 York),
#     "ref accessible men's room #201504244586" (440 Mission). Reading one as
#     a dwelling turns a citation into "each one room" (#273).
_ROOM_DIGITS = r"(?<!\d)\d{1,4}(?!\d)"
#   * DBI hyphenates room numbers, as a range ("rooms 100-121") and as a list
#     ("bth rms 201-205-302-303-304-305"), a shape it never uses for units.
#     The hyphen must join two numbers: before a word it is a dash ("room
#     #248-close partition wall"), and before "/f" it marks a floor ("room
#     6-2/f", which is room 6 on the second floor, not rooms 6 through 2).
#   * it also slash-separates a list, but only a long one, so the room
#     designator drops _UNIT_NUM's fractional branch and takes its own: three
#     or more numbers joined by slashes are a list of rooms ("rooms 715/709/
#     713/711/707/607/..." at 320 Clementina, the trash-room stack), while two
#     are a fraction ("replace with 5/8 type x") and a letter after the slash
#     is a floor ("rm 2/f"). Inheriting the fractional branch made the list
#     count as a single designator and left the tail of it in the sentence.
_ROOM_BASE = (r"(?:" + _ROOM_DIGITS + r"(?:\s*/\s*" + _ROOM_DIGITS + r"){2,}"
              r"|" + _ROOM_DIGITS + r"(?!\s*/))[a-z]?\b")
_ROOM_NUM = (_ROOM_BASE + _NOT_MEASURE +
             r"(?:\s*-\s*" + _ROOM_BASE + _NOT_MEASURE + r"(?!/))*")
_ROOM_RUN = (_ROOM_NUM + r"(?:" + _SEP + r"#?\s*" + _ROOM_NUM +
             r"|\s+#?" + _ROOM_NUM + r"(?![./]))*")
# No lettered branch, unlike UNIT_REF: the hotel corpus holds no "room a", and
# a bare letter after "room" is likelier one of DBI's abbreviations. The
# abbreviation may carry its own period ("rm. 248-close partition wall",
# "rm.#206"); the spelled-out word may not, except in front of "#", because
# "room." otherwise ends a sentence and the number after it opens the next one
# ("powder room. 338 sq ft of new habitable space") — the mistake that makes
# generalize_units non-idempotent (#250).
ROOM_REF = re.compile(
    r"(?:\b(?P<qual>[a-z]+)\s+)?\b(?:rms?\.?|rooms?(?:\.(?=\s*#))?)"
    r"\s*(?:#\s*:?\s*)?(?P<desig>" + _ROOM_RUN + r")", re.I)
# Counts are spelled out, never written as digits, so that the rewrite can
# never produce text it would rewrite again: "toilet rooms guest room 501,505,
# ..." ends "... rooms sixteen guest rooms", where a digit would have left a
# fresh "rooms 16" for the next pass to eat. A run longer than this table
# drops to the bare plural for the same reason; the longest in the corpus is
# 19, so that branch is unreached today.
ROOM_COUNT_WORD = COUNT_WORD | {
    11: "eleven", 12: "twelve", 13: "thirteen", 14: "fourteen",
    15: "fifteen", 16: "sixteen", 17: "seventeen", 18: "eighteen",
    19: "nineteen", 20: "twenty"}


def _generic_room(m) -> str:
    qual = m.group("qual") or ""
    if qual.lower() in ROOM_TYPE_WORD:
        return m.group(0)
    if qual.lower() in DWELLING_WORD:
        lead, kind = "", f"{qual.lower()} room"
    else:
        lead, kind = (f"{qual} " if qual else ""), "room"
    desig = m.group("desig")
    # Plain integers, not _UNIT_NUM: the room designator has no fractional
    # branch (see _ROOM_BASE), so every number in the run is its own room and
    # a slash list counts all of its members rather than half of them.
    n = 0 if "-" in desig else len(re.findall(r"\d+", desig))
    if n == 0 or n not in ROOM_COUNT_WORD:
        return f"{lead}{kind}s"
    return lead + (f"one {kind}" if n == 1 else f"{ROOM_COUNT_WORD[n]} {kind}s")


def is_hotel(roll_use: str | None, building: dict | None) -> bool:
    """Whether a numbered room on this parcel is a dwelling — see HOTEL_USE."""
    if roll_use == HOTEL_USE:
        return True
    named = " ".join(filter(None, ((building or {}).get("name"),
                                   (building or {}).get("former_name"))))
    return roll_use in RESIDENTIAL_USE and bool(HOTEL_NAME.search(named))


def generalize_rooms(text: str | None, *, hotel: bool) -> str | None:
    """Genericize room numbers, but only on a hotel parcel — see HOTEL_USE."""
    return ROOM_REF.sub(_generic_room, text) if text and hotel else text


# What the gate cannot reach, a person read once. Every permit description on a
# residential-but-not-hotel parcel whose room number the gate leaves alone is
# recorded in scripts/permit_room_decisions.json with the evidence and the
# verdict, so the judgment is made once rather than re-derived every time
# somebody notices the sentence again (#273). Keyed by page path *and* permit
# number, because DBI's street-name collisions put the same permit number on
# more than one page (787 of them across the corpus).
DECISIONS_PATH = ROOT / "scripts" / "permit_room_decisions.json"


def _load_room_decisions() -> dict:
    if not DECISIONS_PATH.exists():
        return {}
    out = {}
    for e in json.loads(DECISIONS_PATH.read_text()).get("decisions", []):
        if e.get("verdict") == "rewrite":
            out[(e["path"], str(e["permit"]))] = (e["old"], e["new"])
    return out


ROOM_DECISIONS = _load_room_decisions()


def apply_room_decision(text: str | None, path: str, permit: str | None) -> str | None:
    """Apply the recorded rewrite for one permit description, if there is one.

    Runs last, on the finished sentence, so what the file records is what a
    reader of the page sees. It raises rather than guessing: a decision whose
    "old" text has gone means DBI revised the description under it and the
    sentence needs reading again, which is a person's job and not a default's.
    Already having the "new" text is not a failure — the widened gate may have
    reached the same sentence first — so the rewrite is idempotent.
    """
    hit = ROOM_DECISIONS.get((path, str(permit)))
    if not hit or not text:
        return text
    old, new = hit
    if old not in text:
        if new in text:
            return text
        raise SystemExit(
            f"permit_room_decisions.json: {path} permit {permit} expects\n"
            f"  {old!r}\nin\n  {text!r}\nand it is not there. DBI has revised the "
            f"description; read the sentence again and update the decision.")
    return text.replace(old, new)


def redact(text: str | None) -> str | None:
    """Remove any name on the redaction list, then tidy the wreckage.

    Cutting a name out mid-sentence leaves debris — a dangling "per", an empty
    pair of quotes, an unclosed bracket, doubled punctuation. Tidying only runs
    when a name was actually removed, so untouched text is never rewritten.
    """
    if not text:
        return text
    out = text
    for pattern in REDACTIONS:
        out = pattern.sub(" ", out)
    if out == text:
        return text

    out = re.sub(r"[\"“]\s*[\"”]", " ", out)     # emptied quotes
    out = re.sub(r"\(\s*\)|\[\s*\]", " ", out)             # emptied brackets
    if out.count("(") != out.count(")"):                   # now-unbalanced
        out = out.replace("(", " ").replace(")", " ")
    out = re.sub(r"\s{2,}", " ", out)
    # A connective whose object was the name now points at nothing — either at
    # the end of the clause, or at a second connective that led the rest of the
    # sentence ("notice by john sims on 12-12-2001" leaves "notice by on …").
    out = re.sub(r"\b(?:by|per|from|of|for|with|at|and|in|as)\b\s*(?=[.,;:]|$)", "", out,
                 flags=re.I)
    out = re.sub(r"\b(?:by|per|from|of|for|with|as)\s+(?=(?:by|per|from|of|for|with|at|in|on|as|and|to)\b)",
                 "", out, flags=re.I)
    out = re.sub(r"\s+([,;.:])", r"\1", out)
    out = re.sub(r"([.,;:])\s*[.,;:]+", r"\1", out)        # doubled punctuation
    out = re.sub(r"(^|\.\s)\s*[,;:.]+\s*", r"\1", out)     # punctuation opening a clause
    out = re.sub(r"\s{2,}", " ", out)
    return out.strip(" ,;:-") or None


def clean_description(raw: str | None) -> str | None:
    """Turn DBI's abbreviated, uncased text into one plain sentence."""
    if not raw:
        return None
    s = " ".join(raw.split()).lower()
    for pattern, repl in ABBREV:
        s = re.sub(pattern, repl, s)
    s = re.sub(r"\s+([,;.:])", r"\1", s)
    s = re.sub(r"([,;:])(?=\S)", r"\1 ", s)
    s = re.sub(r"\s{2,}", " ", s).strip(" .,;:-")
    if not s:
        return None
    s = s[0].upper() + s[1:]
    return s + "."


WORK_PATTERNS = [
    (r"soft.?stor(y|ey)|seismic|retrofit", "a seismic retrofit"),
    (r"\bfoundation\b|underpin", "foundation work"),
    (r"\bhorizontal (addition|extension)\b|\brear addition\b|\badd(ition)? (at |to )?(the )?rear\b",
     "a rear addition"),
    (r"\bvertical addition\b|\badd (a )?(third|3rd|fourth|4th) (floor|story)\b",
     "a vertical addition"),
    (r"\baddition\b", "an addition"),
    (r"\bdormer\b", "a dormer"),
    (r"\badu\b|accessory dwelling", "an accessory dwelling unit"),
    (r"\bgarage\b", "garage work"),
    (r"\broof deck\b|\bdeck\b", "deck work"),
    (r"\bfire damage\b|\bfire repair\b", "fire repair"),
    (r"\breroofing\b|\broof\b", "reroofing"),
    (r"\bkitchen\b.*\bbath|bath.*\bkitchen\b", "a kitchen and bathroom remodel"),
    (r"\bkitchen\b", "a kitchen remodel"),
    (r"\bbathroom\b", "a bathroom remodel"),
    (r"\bdry rot\b", "dry-rot repair"),
    (r"\bfacade\b|\bsiding\b|\bstucco\b", "facade work"),
    (r"\bwindow", "window replacement"),
    (r"\bchimney\b", "chimney work"),
    (r"\bstair", "stair work"),
    (r"\bsewer\b|\bplumbing\b", "plumbing work"),
    (r"\belectrical\b", "electrical work"),
]


def work_phrase(permits: list) -> tuple[str, str] | None:
    """Pick the costliest substantive permit and describe it in a few words."""
    best = None
    for p in permits:
        cost = float(p.get("estimated_cost") or 0)
        desc = (p.get("description") or "").lower()
        if not desc:
            continue
        for pattern, phrase in WORK_PATTERNS:
            if re.search(pattern, desc):
                if best is None or cost > best[0]:
                    best = (cost, phrase, (p.get("filed") or "")[:4])
                break
    if not best or not best[2]:
        return None
    return best[1], best[2]


# --------------------------------------------------------------------------
# Building data.json
# --------------------------------------------------------------------------
PERMIT_TIMELINE_MAX = 24


def _permit_cost(p: dict) -> float:
    return max(float(p.get("estimated_cost") or 0), float(p.get("revised_cost") or 0))


def trim_permits(permits: list) -> tuple:
    """Reduce a parcel's permit record to a timeline a person can read.

    A house files a permit every few years; a downtown office tower files one
    per tenant per floor, and DBI holds 3,102 of them for 1 Market Street. Every
    one is a real record, but a 3,102-item timeline is not a page — and the
    figures a reader wants (what was built, what it cost) are drowned by fit-out
    after fit-out. So the page carries the largest filings by stated cost plus
    the earliest on file, and `permit_summary` states how many exist and by what
    rule these were chosen. The DBI query in `sources` returns all of them.

    Nominal $1 street-space and sidewalk-occupancy permits are counted here
    rather than shown, which is what the hand-authored pages do.
    """
    nominal, rest = [], []
    for p in permits:
        desc = (p.get("description") or "").lower()
        (nominal if _permit_cost(p) <= 1 and re.search(r"street space|sidewalk", desc)
         else rest).append(p)
    filed = sorted(x["filed"][:4] for x in permits if x.get("filed"))
    span = (f"{filed[0]}–{filed[-1]}" if filed and filed[0] != filed[-1]
            else (filed[0] if filed else None))

    if len(rest) <= PERMIT_TIMELINE_MAX:
        if not nominal:
            return rest, None
        word = "permit is" if len(nominal) == 1 else "permits are"
        return rest, {k: v for k, v in {
            "count_on_file": len(permits), "range": span,
            "shown_on_page": len(rest),
            "note": (f"{len(nominal)} nominal $1 street-space or sidewalk "
                     f"{word} omitted from the timeline."),
        }.items() if v is not None}

    ranked = sorted(rest, key=_permit_cost, reverse=True)[:PERMIT_TIMELINE_MAX]
    keep = {p["number"] for p in ranked}
    oldest = min((p for p in rest if p.get("filed")),
                 key=lambda p: p["filed"], default=None)
    if oldest and oldest["number"] not in keep:
        ranked.append(oldest)
        keep.add(oldest["number"])
    ranked.sort(key=lambda x: (x.get("filed") or ""), reverse=True)
    note = (f"DBI holds {len(permits):,} permits for this parcel, most of them "
            f"tenant improvements on individual floors. The timeline shows the "
            f"{PERMIT_TIMELINE_MAX} largest by stated cost"
            + (", plus the earliest on file" if oldest and oldest in ranked else "")
            + f"; the DBI query in the sources below returns all {len(permits):,}.")
    if nominal:
        note += (f" {len(nominal):,} of them are nominal $1 street-space or "
                 f"sidewalk permits.")
    return ranked, {k: v for k, v in {
        "count_on_file": len(permits), "range": span,
        "shown_on_page": len(ranked), "note": note,
    }.items() if v is not None}


def permit_entry(r: dict, path: str, hotel: bool = False) -> dict:
    """One DBI permit row as a page's `permits` entry: the description
    generalized (units, hotel rooms), redacted, and with any recorded room
    decision applied."""
    entry = {
        "number": r.get("permit_number"),
        "type": r.get("permit_type_definition"),
        "status": (r.get("status") or "").lower(),
        "filed": ymd(r.get("filed_date") or r.get("permit_creation_date")),
        "status_date": ymd(r.get("status_date")),
        "estimated_cost": num(r.get("estimated_cost")),
        "revised_cost": num(r.get("revised_cost")),
        "description": apply_room_decision(
            redact(generalize_rooms(
                generalize_units(r.get("description")), hotel=hotel)),
            path, r.get("permit_number")),
        "source": "sf-building-permits",
    }
    return {k: v for k, v in entry.items() if v not in (None, "")}


def build_record(parcel: dict, ctx: dict) -> dict:
    """Assemble one page's data.json from the joined dataset rows."""
    roll = parcel["roll"]
    nums = parcel["numbers"]
    lead = nums[0]
    slug = parcel["street_slug"]
    disp = parcel["street_display"]
    addr_range = f"{nums[0]}–{nums[-1]}" if len(nums) > 1 and nums[0] != nums[-1] else None
    title = f"{addr_range or lead} {disp}"
    path = f"/{ctx['city']}/{ctx['area']}/{slug}/{lead.lower()}/"
    lat, lng = parcel["lat"], parcel["lng"]
    block, lot = roll.get("block"), roll.get("lot")
    apn = parcel["apn"]

    rec: dict = {
        "address": f"{title}, {ctx['city_display']}, {ctx['state']} {parcel['zip']}",
        "path": path,
        "apn": apn,
        "block": block,
        "lot": lot,
        "eas_baseid": parcel.get("eas_baseid"),
        "coordinates": {"lat": round(lat, 6), "lng": round(lng, 6)},
    }
    if addr_range:
        rec["address_range"] = addr_range
        rec["street_numbers_on_parcel"] = nums
    if parcel.get("other_street_addresses"):
        rec["also_addressed"] = parcel["other_street_addresses"]

    p: dict = {}
    for key, field in (("year_built", "year_property_built"), ("units", "number_of_units"),
                       ("stories", "number_of_stories"), ("rooms", "number_of_rooms"),
                       ("bathrooms", "number_of_bathrooms"), ("bedrooms", "number_of_bedrooms"),
                       ("lot_area_sqft", "lot_area"), ("building_area_sqft", "property_area"),
                       ("basement_area_sqft", "basement_area"), ("lot_depth_ft", "lot_depth"),
                       ("lot_frontage_ft", "lot_frontage")):
        v = num(roll.get(field))
        if v:
            p[key] = v
    p["use"] = roll.get("use_definition")
    p["property_class"] = roll.get("property_class_code_definition")
    if roll.get("construction_type"):
        p["construction_type_code"] = roll["construction_type"]
    if roll.get("zoning_code") and roll["zoning_code"] != "NA":
        p["zoning"] = ZONING.get(roll["zoning_code"], roll["zoning_code"])
    p["supervisor_district"] = num(roll.get("supervisor_district")) or num(parcel.get("supervisor"))
    p["assessor_neighborhood"] = roll.get("assessor_neighborhood")
    p["analysis_neighborhood"] = roll.get("analysis_neighborhood")
    if roll.get("property_location"):
        p["property_location_raw"] = roll["property_location"]
    rec["parcel"] = {k: v for k, v in p.items() if v not in (None, "")}

    a: dict = {"roll_year": ctx["roll_year"]}
    for key, field in (("assessed_land_value", "assessed_land_value"),
                       ("assessed_improvement_value", "assessed_improvement_value"),
                       ("assessed_fixtures_value", "assessed_fixtures_value")):
        v = num(roll.get(field))
        if v:
            a[key] = v
    if roll.get("current_sales_date"):
        a["last_sale_date"] = ymd(roll["current_sales_date"])
    rec["assessment"] = a

    h = ctx["historic"].get(apn)
    if h:
        code = (h.get("ceqacodea10a11") or h.get("ceqacode") or "").strip()
        base = (h.get("ceqacode") or "").strip()
        rec["historic_status"] = {k: v for k, v in {
            "ceqa_status_code": base or None,
            "ceqa_status_code_article_10_11": code or None,
            "ceqa_status_label": (CEQA_LABEL.get(base) or "").capitalize() or None,
            "reason": h.get("ceqacodereason") or None,
            "yearbuilt": h.get("yearbuilt") or None,
            "survey_name": h.get("name") or None,
            "in_article_10_11_historic_district": code == "A*",
            "source": "sf-planning",
        }.items() if v is not None}

    hits = merge_districts(districts_at(lng, lat, ctx["districts"]))
    if hits:
        def as_record(e):
            return {k: v for k, v in {
                "name": e["name"],
                "california_register_status": register_status(e["cr"]),
                "national_register_status": register_status(e["nr"]),
                "article_10_11_status": ("Article 10 historic district" if e["a10"] else
                                         "Article 11 conservation district" if e["a11"] else
                                         "No local landmark protection"),
                "local_landmark_protection": e["a10"] or e["a11"],
                "period_of_significance": (e["pos"] or "").replace("-", "–").replace(
                    " – ", "–") or None,
                "source": "sf-historic-districts",
            }.items() if v is not None}

        rec["historic_district"] = as_record(hits[0])
        if len(hits) > 1:
            rec["also_in_districts"] = [as_record(e) for e in hits[1:]]

    hotel = is_hotel(p.get("use"), rec.get("building"))
    permits = [permit_entry(r, path, hotel) for r in parcel["permits"]]
    permits.sort(key=lambda x: (x.get("filed") or ""), reverse=True)
    rec["permits"], summary = trim_permits(permits)
    if summary:
        rec["permit_summary"] = summary

    q = urllib.parse.quote
    rec["sources"] = [
        {"id": "sf-eas-addresses",
         "name": "SF Enterprise Addressing System via DataSF",
         "query": (f"https://data.sfgov.org/resource/{DS_EAS}.json?street_name="
                   f"{q(parcel['street_name'])}&street_type={parcel['street_type']}"
                   f"&address_number={lead}"),
         "retrieved": ctx["retrieved"]},
        {"id": "sf-assessor-roll",
         "name": (f"SF Office of the Assessor-Recorder via DataSF "
                  f"({ctx['roll_year']} secured roll)"),
         "query": (f"https://data.sfgov.org/resource/{DS_ROLL}.json?parcel_number={apn}"
                   f"&$order=closed_roll_year%20DESC&$limit=1"),
         "retrieved": ctx["retrieved"]},
        {"id": "sf-building-permits",
         "name": "SF Dept. of Building Inspection via DataSF",
         "query": (f"https://data.sfgov.org/resource/{DS_PERMITS}.json?"
                   f"block={block}&lot={lot}"),
         "retrieved": ctx["retrieved"]},
    ]
    if h:
        rec["sources"].append(
            {"id": "sf-planning",
             "name": "SF Planning Department — Historic Resource Status by Parcel via DataSF",
             "query": f"https://data.sfgov.org/resource/{DS_HISTORIC}.json?apn={apn}",
             "retrieved": ctx["retrieved"]})
    if hits:
        rec["sources"].append(
            {"id": "sf-historic-districts",
             "name": "SF Planning Department — Historic Districts via DataSF",
             "query": (f"https://data.sfgov.org/resource/{DS_DISTRICTS}.json?$where="
                       f"intersects(the_geom,%20%27POINT({lng}%20{lat})%27)"),
             "retrieved": ctx["retrieved"]})

    return rec


# --------------------------------------------------------------------------
# Rendering index.html from data.json
# --------------------------------------------------------------------------
def esc(s) -> str:
    """Escape for text content — apostrophes stay readable in the source."""
    return html.escape(str(s), quote=False)


def esca(s) -> str:
    """Escape for an attribute value."""
    return html.escape(str(s), quote=True)


def icon_html(icon: str) -> str:
    """Render icon HTML for either CSS mask (ic-*) or HugeIcons font (hgi-*) classes."""
    if icon.startswith("hgi-"):
        return f'<i class="hgi-stroke {icon}"></i>'
    else:
        return f'<span class="ic {icon}"></span>'


def indent_block(text: str, pad: str) -> str:
    return "\n".join(pad + line if line else line for line in text.split("\n"))


PHOTO_KEYS = frozenset({
    "file", "width", "height", "title", "author", "author_url", "cropped",
    "license", "license_url", "source_url", "contributed", "own", "retrieved",
})

# The name the credit gives a photo's source, by host. A contributed photo,
# taken for this site, has no source page and gets no "via".
PHOTO_SOURCES = {
    "commons.wikimedia.org": "Wikimedia Commons",
    "unsplash.com": "Unsplash",
    "www.pexels.com": "Pexels",
    "pexels.com": "Pexels",
}


def page_photo(rec: dict) -> dict | None:
    """The page's own photograph of the building, where it has one: `photo`
    in data.json or place.json, an openly licensed picture committed beside
    the page in `assets/`. None when the page has none, or when the file it
    names is missing — the page then falls back to Street View rather than
    print a broken image."""
    photo = rec.get("photo")
    if not isinstance(photo, dict) or not photo.get("file") or not rec.get("path"):
        return None
    if not (ROOT / rec["path"].strip("/") / photo["file"]).is_file():
        return None
    return photo


def tidy_credit(text: str) -> str:
    """A credit's author or title as a reader should see it: Commons often
    hands back "Fred Hsu ( Wikipedia:User:Fredhsu )", padded inside the
    brackets and with doubled spaces. The data keeps what the source said."""
    text = " ".join(str(text).split())
    return re.sub(r"\s+([)\]])", r"\1", re.sub(r"([(\[])\s+", r"\1", text))


def photo_credit_html(photo: dict) -> str:
    """The attribution a Commons license asks for — title, author, license,
    and where the file came from — in the form Commons itself suggests:
    “Title” by Author, cropped, CC BY-SA 4.0, via Wikimedia Commons. Public domain and
    CC0 owe no credit, and get it anyway: the reader still wants to know whose
    picture it is."""
    def a(href, text):
        return f'<a href="{esca(href)}">{esc(text)}</a>' if href else esc(text)

    bits = f"“{esc(tidy_credit(photo['title']))}”" if photo.get("title") else "Photo"
    author = photo.get("author")
    if author:
        bits += " by " + a(photo.get("author_url"), tidy_credit(author))
    # Photos are published in their own shape; one is cut only to keep a
    # person out of it. CC BY 4.0 asks that a change be said; the older
    # versions are owed it too.
    if photo.get("cropped"):
        bits += ", cropped"
    lic = photo.get("license") or ""
    if lic:
        lic_text = "public domain" if lic.lower() == "public domain" else lic
        bits += ", " + a(photo.get("license_url"), lic_text)
    url = photo.get("source_url")
    if url:
        host = urllib.parse.urlsplit(url).hostname or ""
        bits += ", via " + a(url, PHOTO_SOURCES.get(host, host))
    return bits


def facade_media(rec: dict, label: str, cls: str = "media", indent: str = "",
                 caption: bool = True, note: str | None = None,
                 carousel: bool = False) -> str:
    """The picture of the building, wherever a page or a card shows one: the
    page's own photo when it has one (`page_photo`), and Street View when it
    does not. Every hero and every card routes through here, so a photo added
    to data.json replaces Street View everywhere at once.

    Either way the block is a `<ktp-streetview>`, so `location` stays readable
    by anything that reads it off the page — the homepage map takes its news
    dots from those attributes. With a photo the figure carries the `<img>`
    and no `.media-empty`, and site.js leaves a figure without one untouched,
    so the photo needs no script and Street View never overwrites it.

    `caption=False` drops the credit line, for a small card that links to the
    page: the page carries the full attribution, which every license here
    allows. `note` is the placeholder's explanatory line when there is no
    photo.

    A photo is framed in its own shape: the `<img>` carries its `width` and
    `height`, and site.css sizes the frame from them, so a photo of any shape
    shows whole. A portrait figure gets
    `media-portrait`, which caps its width so the frame stays about as tall as
    a landscape one rather than doubling the hero.

    `carousel=True` (the hero) makes a photo the first of two slides, with
    Street View last: a `.media-track` holding the photo and its credit as one
    slide, then a `hidden` slide around the usual `.media-empty`. With no
    script, or no Maps key, that slide stays hidden and the photo shows alone,
    exactly as before; site.js fills it, shows it once the image has loaded,
    and only then adds the dots and arrows."""
    lat, lng = rec["coordinates"]["lat"], rec["coordinates"]["lng"]
    photo = page_photo(rec)
    if photo:
        src = posixpath.normpath(rec["path"] + photo["file"])
        size = (f' width="{int(photo["width"])}" height="{int(photo["height"])}"'
                if photo.get("width") and photo.get("height") else "")
        # The hero's photo is the first thing on the page, so only a card's
        # waits for the reader to scroll to it.
        lazy = '' if "media-lift" in cls else ' loading="lazy"'
        img = (f'<img src="{esca(src)}"{size} alt="{esca("Photo of " + label)}"'
               f'{lazy} decoding="async">')
        # The site's own photos (`"own": true`, Stan's) carry no credit line.
        credit = (f'<figcaption class="photo-credit">{photo_credit_html(photo)}</figcaption>'
                  if caption and not photo.get("own") else "")
        if photo.get("width") and photo.get("height") \
                and int(photo["height"]) > int(photo["width"]):
            cls += " media-portrait"
            # Its width over height, so site.css can narrow a taller-than-3:4
            # portrait further and every portrait stands the same height.
            ar = f'{int(photo["width"]) / int(photo["height"]):.4f}'.rstrip("0")
            shape = f' style="--ar:{ar}"'
        else:
            shape = ""
        if carousel:
            cls += " media-carousel"
            inner = ('  <div class="media-track">\n'
                     '    <figure class="media-slide">\n'
                     f'      {img}'
                     + (f'\n      {credit}' if credit else "")
                     + '\n    </figure>\n'
                     '    <div class="media-slide media-slide-sv" hidden>\n'
                     '      <div class="media-empty" data-nosnippet><span class="ic ic-pin"></span></div>\n'
                     '    </div>\n'
                     '  </div>')
        else:
            inner = f'  {img}' + (f'\n  {credit}' if credit else "")
    else:
        shape = ""
        inner = ("  <div class=\"media-empty\" data-nosnippet>\n"
                 "    <span class=\"ic ic-pin\"></span>\n"
                 f"    <span>{lat:.4f}, {'−' if lng < 0 else ''}{abs(lng):.4f}</span>"
                 + (f"\n    <small>{esc(note)}</small>" if note else "")
                 + "\n  </div>")
    block = (f'<ktp-streetview location="{lat},{lng}" label="{esca(label)}"{shape}>\n'
             f'  <figure class="{cls}">\n'
             f'{indent_block(inner, "  ")}\n'
             f'  </figure>\n'
             f'</ktp-streetview>')
    return indent_block(block, indent)


STREETVIEW_NOTE = "Street View appears here once a Google Maps embed key is configured."


def feedback_url(title: str, path: str) -> str:
    return (f"{REPO}/issues/new?template=page-feedback.yml"
            f"&amp;title={urllib.parse.quote_plus('Feedback: ' + title)}"
            f"&amp;page={urllib.parse.quote(path, safe='')}")


def page_title(rec: dict) -> str:
    return rec["address"].split(",")[0]


def building_name(rec: dict) -> str | None:
    """The name the building is known by, for the hero's heading and the
    `<title>` — where a page's research found one. A tower marketed under its
    own address ("101 Second Street") has no name the heading adds, so it is
    headed by the address like any unnamed page.

    Without one, a city landmark is headed by the name it was designated under:
    "Garcia & Maggini Warehouse" is what the city calls 128 King Street.
    """
    name = ((rec.get("building") or {}).get("name")
            or (rec.get("city_landmark") or {}).get("name")
            or (parcel_place(rec) or ("", ""))[1] or "")
    name = re.sub(r"\s+", " ", name).strip()
    return name if name and name.lower() != page_title(rec).lower() else None


def hero_lines(rec: dict) -> tuple[str, str]:
    """An address page's `<h1>` and the first clause of its `.sub`: the name
    over the address for a named building, the address over the building type
    for the rest. The homepage map's cards show the same pair, so it is
    computed once, here. The `.sub`'s neighborhood clause is left to
    `render_html`, which is the only place that wants it."""
    title, name = page_title(rec), building_name(rec)
    if name:
        return name, title
    p = rec.get("parcel", {})
    return title, page_type(rec)


# A search result shows about 160 characters of a description; a lead's first
# sentence much longer than this would be cut mid-thought, so the page says
# what the building is instead.
META_SENTENCE_MAX = 200
# A shorter one is a fragment that needs the building's type beside it.
META_LEAD_ALONE = 60


def lead_sentence(rec: dict) -> str:
    """The first sentence of the page's own prose lead, or "" where there is
    none or it runs too long to stand as a description."""
    lead = ((rec.get("narrative") or {}).get("lead") or "").strip()
    if not lead:
        return ""
    lead = " ".join(lead.split())
    # A full stop that ends a sentence: after a lowercase word or a digit, not
    # after an initial ("J. Francis Ward") or "St.", and before a capital.
    m = re.search(r"(?<=[a-z0-9\)\u201d\"'])[.!?](?=\s+[\u201c\"A-Z]|$)", lead)
    first = lead[:m.end()] if m else lead
    if len(first) > META_SENTENCE_MAX or re.search(r"\bSt\.$", first):
        return ""
    return first


def meta_description(rec: dict) -> str:
    """The page's `<meta name="description">`: its name and address, then the
    page's own hook. A hand-written `hook` wins, as it does on the street hub;
    then the first sentence of the prose lead; then the hook a hub derives
    from the building's data (`hook_for`), which names its type, its year, its
    district and the work its permits record — so no two neighbors share one
    template line, and Google has no reason to write its own.
    """
    name = building_name(rec)
    where = f"{name} ({page_title(rec)})" if name else page_title(rec)
    hook = (rec.get("hook") or "").strip()
    if not hook:
        lead = lead_sentence(rec)
        # A lead that opens on a fragment ("Sullivanesque in style.") leans on
        # the hero above it, so here it follows what the building is.
        hook = (lead if len(lead) >= META_LEAD_ALONE
                else " ".join(x for x in (hook_for(rec), lead) if x))
    if hook and not hook.endswith((".", "!", "?")):
        hook += "."
    return f"{where}, San Francisco. {hook}"


def heading_html(rec: dict, heading: str) -> str:
    """The hero's `<h1>`. A name-headed page leads it with its building type as
    a glyph — the name usually says what the building is, so a word would
    repeat it — and the type stays in the glyph's label for a screen reader."""
    if not building_name(rec):
        return f"<h1>{esc(heading)}</h1>"
    p = rec.get("parcel", {})
    btype = page_type(rec)
    return (f'<h1 class="named"><i class="hgi-stroke {building_icon(btype)} type-icon" '
            f'role="img" aria-label="{esca(btype)}" title="{esca(btype)}"></i>'
            f'{esc(heading)}</h1>')


def named_icon(rec: dict) -> str:
    """The glyph `heading_html` leads a named page's `<h1>` with, "" for an
    address-headed page."""
    if not building_name(rec):
        return ""
    p = rec.get("parcel", {})
    return building_icon(page_type(rec))


def named_link_text(name: str | None, icon: str, address: str) -> str:
    """A link to another building, labelled the way its page is headed: the
    type glyph and the name where it has one, else the address."""
    if not name:
        return esc(address)
    glyph = (f'<i class="hgi-stroke {icon} type-icon" aria-hidden="true"></i>'
             if icon else "")
    return f"{glyph}{esc(name)}"


def tags_html(rec: dict) -> str:
    p = rec.get("parcel", {})
    out = []
    # The name the city's survey files this building under, where a page
    # records one — identity, and the first thing to say. Deliberately the
    # top-level key only: `historic_status.survey_name` carries a name on
    # 1,795 seeded pages that have never shown one, and putting a tag on all
    # of them is a decision about the corpus, not a renderer gap. Flagged on
    # issue #145 for a human.
    named = rec.get("survey_name")
    if named:
        out.append(("ic-pin", named))
    # No year built here: it is a dated fact, so it opens the timeline instead
    # (see `built_item`). And no building-type tag at all: an address-headed
    # page states the type as the `.sub` line under the address, and a
    # name-headed one as the icon beside its `<h1>` (see `heading_html`).
    if p.get("stories"):
        s = p["stories"]
        out.append(("hgi-stairs-01", f"{s} stor{'y' if s == 1 else 'ies'}"))
    # The roll's measurements. They were a band of stat tiles; as tags they
    # sit with the rest of the building's particulars at the weight of a
    # fact, not a headline. Building area needs no label: a bare floor area
    # beside the type and stories reads as the building's own.
    out.extend(measurement_tags(p))
    ctype = construction(rec)
    if ctype:
        out.append(("hgi-crane-tower", ctype))
    if p.get("zoning"):
        out.append(("ic-plan", f"Zoned {p['zoning']}"))
    if rec.get("public_open_space"):
        n = len(rec["public_open_space"])
        out.append(("ic-pin", "Privately owned public open space"
                    + (f" ×{n}" if n > 1 else "")))
    hs = rec.get("historic_status") or {}
    label = CEQA_TAG.get((hs.get("ceqa_status_code") or "").strip())
    if label:
        out.append(("hgi-castle-02", label))
    # After the CEQA classification, which is the general finding: a
    # designation is the specific one, and it is the building's own.
    out.extend(landmark_tags(rec))
    # The roll's last recorded sale. It was an "at a glance" row; as a tag it
    # reads in a glance without a panel to open. A date, not a party: who
    # bought it is never printed.
    sold = (rec.get("assessment") or {}).get("last_sale_date")
    if sold:
        out.append(("hgi-sale-tag-02", f"Sold {long_date(sold)}"))
    return "\n".join(f'        <li class="tag">{icon_html(i)}'
                     f'{f"<span>{t}</span>" if isinstance(t, Markup) else esc(t)}</li>'
                     for i, t in out)


class Markup(str):
    """Tag text that is already HTML (an area's superscript), not to be escaped.
    It renders inside a <span>: `.tag` is a flex row, so bare text and a <sup>
    would be two items with the gap between them."""


def area(sqft: int) -> Markup:
    return Markup(f"{sqft:,} ft<sup>2</sup>")


def lot_area(sqft: int) -> Markup:
    return Markup(f"{area(sqft)} lot area")


def plural(n: int, word: str) -> str:
    return f"{n:,} {word}{'' if n == 1 else 's'}"


def measurement_tags(p: dict) -> list:
    out = []
    if p.get("building_area_sqft"):
        out.append(("hgi-coordinate-01", area(p["building_area_sqft"])))
    if p.get("lot_area_sqft"):
        out.append(("ic-lot", lot_area(p["lot_area_sqft"])))
    # Only when the building type doesn't already carry the count ("12-unit
    # apartment building", "Two-flat") — never state a fact twice.
    units = p.get("units")
    if units and units > 1 and not re.search(
            r"\d|\bTwo\b|\bThree\b|\bFour\b", building_type(p.get("property_class"), dwelling_units(p))):
        # A commercial condominium's lots are offices and shops: the
        # Warfield's twenty-three are office floors and a theater.
        pclass = (p.get("property_class") or "").lower()
        commercial_condo = "condo" in pclass and not pclass.startswith("condominium")
        out.append(("ic-layers",
                    plural(units, "parcel" if p.get("airspace") else
                           "unit" if commercial_condo else "residential unit")))
    if p.get("rooms"):
        out.append(("hgi-door-01", plural(p["rooms"], "room")))
    if p.get("bedrooms"):
        out.append(("hgi-bed", plural(p["bedrooms"], "bedroom")))
    if p.get("bathrooms"):
        out.append(("hgi-toilet-01", plural(p["bathrooms"], "bathroom")))
    return out


def surveys_of(rec: dict) -> list:
    surveys = rec.get("historic_survey") or []
    return [surveys] if isinstance(surveys, dict) else [s for s in surveys if s]


def construction(rec: dict) -> str:
    """The construction hero tag: the assessor's code where the roll gives one
    we can name, else the first survey that recorded a frame — the 1990
    unreinforced-masonry survey's is the common case. One tag, never a row as
    well (see `one_survey_panel_html`)."""
    ctype = CONSTRUCTION.get(((rec.get("parcel") or {})).get("construction_type_code"))
    return ctype or next((s["frame"] for s in surveys_of(rec) if s.get("frame")), "")


def dead_permit_phrase(dropped: dict) -> tuple[str, int]:
    """"4 expired or cancelled permits", with the count, or ("", 0) for none.

    Names the statuses the page actually dropped, not the pair it filters on: a
    reader told "expired or cancelled" about two filings that both expired has
    been handed a possibility where the record holds a fact.
    """
    n = sum(dropped.values())
    if not n:
        return "", 0
    kinds = " or ".join(w for w in ("expired", "cancelled") if dropped.get(w))
    return f"{n} {kinds} {'permit' if n == 1 else 'permits'}", n


def omission_phrase(nominal: int, dropped: dict) -> str:
    """The one sentence for filings the rail leaves out, however many kinds.

    BLOCKS.md gives the line under the rail one job first — the filings
    deliberately excluded — and a page can exclude on two grounds at once: a
    nominal $1 street-space filing and a permit that expired. Two sentences for
    that is two sentences saying "omitted", so they share one.
    """
    parts = []
    if nominal:
        parts.append(f"{nominal} nominal $1 street-space "
                     f"{'permit' if nominal == 1 else 'permits'}")
    dead, n = dead_permit_phrase(dropped)
    if dead:
        parts.append(dead)
    if not parts:
        return ""
    return (" and ".join(parts)
            + (" is omitted." if nominal + n == 1 else " are omitted."))


def permit_items(rec: dict, indent: str) -> tuple:
    """(items, disclosure) — the permit half of the timeline.

    Each item is a `(date_key, html)` pair so it can be interleaved with the
    historical entries; `disclosure` is the sentence about filings deliberately
    left out. It comes back as text rather than markup because `timeline_html`
    runs it together with the record notes from `unknowns` into the single line
    under the finished rail.

    The item leads with its date and the record's own particulars — status,
    permit number, cost — on one line, and gives the second line to what the
    work was (issue #285). A permit's meta row was three chips under a
    sentence, which cost every item a third line of rail for facts a reader
    scanning for *what happened here* skips; beside the date they read as the
    dateline's own footnotes, and the sentence stands alone.
    """
    permits = rec.get("permits", [])
    # Pages written before `permit_summary` existed still carry their nominal
    # $1 street-space filings in `permits`; drop those here as before.
    note = (rec.get("permit_summary") or {}).get("note")
    shown, omitted, dropped = [], 0, {}
    for p in permits:
        cost = p.get("estimated_cost") or p.get("revised_cost") or 0
        desc = (p.get("description") or "").lower()
        status = (p.get("status") or "").strip().lower()
        # A permit somebody wrote a sentence for is one they decided belongs on
        # the page, so the nominal-filing filter lets it through. Without that,
        # a $1 revision to a garage permit that happens to say "minor sidewalk
        # encroachment" is dropped as a street-space filing, which is what it
        # is not.
        if (not note and cost <= 1 and not p.get("description_edited")
                and re.search(r"street space|sidewalk", desc)):
            omitted += 1
            continue
        # An expired or cancelled filing describes work the city never let
        # happen. No `description_edited` exception here, unlike the filter
        # above: that one reads a sentence and can misjudge it, while DBI's
        # status is the record itself, so a hand-polished description of work
        # that never happened is still work that never happened.
        if status in PERMIT_OMIT:
            dropped[status] = dropped.get(status, 0) + 1
            continue
        shown.append(p)
    if note:
        # `permit_summary.note` is a stored sentence that already accounts for
        # what the timeline leaves out, so the dropped filings join it as a
        # second clause rather than a second "…are omitted."
        dead, n = dead_permit_phrase(dropped)
        disclosure = note + (f" {dead} {'is' if n == 1 else 'are'} not shown."
                             if dead else "")
    else:
        disclosure = omission_phrase(omitted, dropped)
    if not shown:
        # No items, but the count of what was left out still belongs under the
        # rail: on 333 pages every permit on file expired or was cancelled, and
        # a page that simply shows no permit record is claiming DBI holds none.
        return [], disclosure
    items = []
    for p in shown:
        css, icon, word, muted = PILL.get(p.get("status", ""),
                                          ("pill-warn", "ic-clock",
                                           (p.get("status") or "Filed").capitalize(), False))
        # `description` is DBI's own words and stays that way — it is what the
        # `sf-building-permits` citation vouches for, and the redaction pass
        # and the unit-generalizer both read it. `description_edited` is the
        # sentence a person wrote after reading the filing against the rest of
        # the record, and it carries what the raw text cannot: that this was
        # the only part of a project ever carried through, that the matching
        # filing for the next flat was cancelled. Where it exists it wins;
        # `clean_description` is the mechanical fallback, not the editor.
        desc = p.get("description_edited") or \
            clean_description(p.get("description")) or \
            f"{(p.get('type') or 'Permit').capitalize()}."
        cost = p.get("estimated_cost")
        if cost in (None, ""):
            cost = p.get("revised_cost")
        meta = []
        if (p.get("status") or "").strip().lower() not in PILL_IMPLIED:
            # A pill only where the status is not the one every other permit
            # has; `PILL` is still read for the muted flag either way.
            meta.append(f'{indent}        <span class="pill {css}">'
                        f'{icon_html(icon)}{esc(word)}</span>')
        meta.append(f'{indent}        <a href="https://dbiweb02.sfgov.org/dbipts/default.aspx'
                    f'?page=Permit&amp;PermitNumber={esca(p["number"])}">'
                    f'Permit {esc(p["number"])}</a>')
        if cost:
            tier = cost_tier(float(cost))
            meta.append(f'{indent}        <span class="cost" data-tier="{tier}" '
                        f'aria-label="{TIER_LABEL[tier]}"><b>$</b><b>$</b><b>$</b></span>')
            meta.append(f'{indent}        <span class="cost-amt">${int(float(cost)):,}</span>')
        items.append((date_key(p.get("filed")),
            f'{indent}  <li class="vtl-item{" is-muted" if muted else ""}">\n'
            f'{indent}    <div class="vtl-head">\n'
            f'{indent}      <div class="vtl-date">{month_year(p.get("filed"))}</div>\n'
            f'{indent}      <div class="vtl-meta">\n'
            + "\n".join(meta) + "\n"
            f'{indent}      </div>\n'
            f'{indent}    </div>\n'
            f'{indent}    <p class="vtl-desc">{esc(desc)}</p>\n'
            f'{indent}  </li>'))
    return items, disclosure


DEMOLITION = re.compile(r"\bdemoli", re.I)
# Work inside or beside a building that stayed up: "interior demolition",
# "demolish non-bearing partitions", "demolish storage shed".
PARTIAL_DEMOLITION = re.compile(r"interior|non-? ?structural|partition|\bshed\b|partial", re.I)


BUILT_EVENT = re.compile(r"\b(built|completed)\b", re.I)


def names_builder(text: str | None, builder: str) -> bool:
    """Whether a sentence already names the builder, read loosely.

    Sources spell the same contractor "T. C. Cochrane" and "T. C. Cochran", or
    drop the "Co. Inc.", so this asks for any distinctive word of the name
    rather than the whole string, and drops each word's last letter.
    """
    text = (text or "").lower().replace("’", "'")
    words = re.findall(r"[a-z'][a-z'&.-]{3,}", builder.lower().replace("’", "'"))
    words = [w.strip(".") for w in words
             if w.strip(".") not in ("company", "brothers", "construction", "inc",
                                     "corp", "corporation", "builders", "sons",
                                     "brickwork", "carpentry")]
    return any(w[:-1] in text for w in words if len(w) > 3)


def built_sentence(lead: str, builder: str | None, note: str | None) -> str:
    """"Built." with the builder folded in, where the record names one.

    The builder was an "at a glance" row of its own until it moved here: who put
    the building up is part of the fact that it went up, so it reads with the
    year rather than in a spec list. `builder_note` qualifies the name ("Also
    built 100–102 Corbett Avenue.") and follows it as a sentence of its own.
    """
    out = f"{lead} by {str(builder).strip()}." if builder else f"{lead}."
    if note:
        note = str(note).strip()
        out += " " + (note if note.endswith((".", "!", "?")) else note + ".")
    return out


# The assessor's roll gives 1900 as the year built where it holds no real
# date for an old building. Across the 2024 roll (DataSF wv5m-vpq2) 14,654
# parcels carry 1900, against 162 for 1901 and 18 for 1899 — the year the
# roll's other round-number heaps (1880, 1885, 1890, 1895) fall short of by
# a factor of twenty. On the pages here that carry 1900 and also have a
# construction entry from another source, about two-thirds of those entries
# date the building earlier, back to the 1850s, and the rest later: City
# Hall (1912–15), a Julia Morgan cottage built after the fire. So 1900 reads
# as "an old building the roll doesn't date", which the rail says as "By
# 1900", and stands down for any source that dates the building itself.
ROLL_FLOOR_YEAR = 1900


def is_roll_floor(year) -> bool:
    return str(year or "").strip() == str(ROLL_FLOOR_YEAR)


def placeholder_superseded(rec: dict) -> bool:
    """Whether the roll's placeholder 1900 gives way to a source's own date.

    Any source that dates the building — a construction entry, an entry saying
    it was built or completed, a published completion year, a survey's year
    built other than the roll's — says more than "by 1900" does, and often
    contradicts it. The roll's figure then has nothing left to add, and the
    rail would otherwise print a second, vaguer construction beside the real
    one.
    """
    if not is_roll_floor((rec.get("parcel") or {}).get("year_built")):
        return False
    b = rec.get("building") or {}
    hy = (rec.get("historic_status") or {}).get("yearbuilt")
    if b.get("completed") or (hy and not is_roll_floor(hy)):
        return True
    return any(date_key(e.get("date"))[0] != 9999
               and e.get("kind") != "alteration"
               and (e.get("kind") == "construction"
                    or BUILT_EVENT.search(e.get("description") or ""))
               for e in history_entries(rec))


def built_item(rec: dict, indent: str) -> list:
    """The assessor's year built, as the entry the rest of the timeline hangs off.

    It was a "Built 1896" tag in the hero until issue #132: a dated fact
    standing outside the one sequence a reader reads dates in, which left every
    rail starting at whichever permit DBI happened to keep.

    "Current structure built" only where the record shows the parcel was
    cleared first — a whole building demolished on a permit filed before the
    assessor's year and not cancelled, withdrawn or expired. That is the sole
    signal this reads, deliberately: 1,484 pages carry something dated earlier
    than their build year, and on all but a fraction of them it is this
    building's own design or construction, attributed a few years before the
    roll's rounded year ("Designed by Ernest Coxhead", 1895, under a build year
    of 1900). Calling that a previous structure would be a claim no source
    made. 162 pages meet the demolition test.
    """
    year = (rec.get("parcel") or {}).get("year_built")
    if not year or placeholder_superseded(rec):
        return []
    # A source that says the building was finished, in the year the assessor
    # gives, has already opened the rail — and it says more than "Built." does,
    # naming the contractor who finished it. Stand down rather than print the
    # same year twice, the way the "Completed" spec row already does when it
    # matches the roll. The test is deliberately the completion words and the
    # year together, so an entry that merely shares the year ("Lot created by
    # subdividing the Cassin parcel", 1953) leaves the entry standing.
    #
    # This reads every dated entry the rail carries: 872 of the 8,032
    # `historical_record` entries, across 863 pages, match. Seven of those 863
    # stand the entry down on a completion that is not this building's — the
    # branch library further along Taraval, a garage next door at 1960
    # Washington, the neighbourhood platted out around the parcel — and on
    # four of them no other same-year entry says the building went up. That is
    # the price of one regex reading prose; the seven are listed on this
    # change's PR, and the fix for them is a sentence in their `data.json`,
    # not a narrower test here, which would only stand the entry down on
    # fewer real completions.
    #
    # The builder rides on this entry ("Built by Elis J. Ekstrom."), so standing
    # down must not lose them: a completion entry that names someone else, or
    # no one, leaves the entry standing to carry the name, and so does a
    # `builder_note`, which no source entry says in our words.
    b = rec.get("building") or {}
    builder, note = b.get("builder"), b.get("builder_note")
    finished = [e for e in history_entries(rec)
                if date_key(e.get("date"))[0] == int(year)
                and BUILT_EVENT.search(e.get("description") or "")]
    if finished and not note and (not builder or any(names_builder(e.get("description"), builder)
                                                     for e in finished)):
        return []
    replaced = any(
        date_key(p.get("filed"))[0] < int(year)
        and DEMOLITION.search(p.get("description") or "")
        and not PARTIAL_DEMOLITION.search(p.get("description") or "")
        # A demolition that was cancelled, withdrawn or expired is a plan, not
        # a cleared lot — the rail mutes those items for the same reason.
        and not PILL.get(p.get("status", ""), ("", "", "", False))[3]
        for p in rec.get("permits") or [])
    # Where the page's own sources date the building otherwise, a bare
    # "Built." under the roll's year reads as a second construction. The roll's
    # year stays — it is what the city records — but says whose it is, and the
    # line under the rail says what the disagreement is.
    if disputed_year(rec):
        desc = "Assessor’s “built” date."
        if builder or note:
            desc += " " + built_sentence("Built", builder, note)
    else:
        desc = built_sentence("Current structure built" if replaced else "Built", builder, note)
    # The roll's 1900 is not a year anyone recorded the building going up (see
    # `ROLL_FLOOR_YEAR`), so the rail dates it the way it dates any other hedge:
    # ahead of everything else that year, and in words that say it is a bound.
    floor = is_roll_floor(year)
    return [((int(year), -1, -1) if floor else (int(year), 0, 0),
             f'{indent}  <li class="vtl-item">\n'
             f'{indent}    <div class="vtl-date">{f"By {year}" if floor else year}</div>\n'
             f'{indent}    <p class="vtl-desc">{esc(desc)}</p>\n'
             f'{indent}  </li>')]


def disputed_year(rec: dict) -> bool:
    """Whether a source the page cites dates the building other than the roll:
    a published completion year, a survey's year built, or a recorded
    `completed_conflict`.
    """
    year = str((rec.get("parcel") or {}).get("year_built") or "")
    b = rec.get("building") or {}
    hy = (rec.get("historic_status") or {}).get("yearbuilt")
    return bool(year) and bool(
        (b.get("completed") and str(b["completed"]) != year)
        or (hy and str(hy) != year)
        or b.get("completed_conflict"))


def completed_item(rec: dict, indent: str) -> list:
    """A published completion year that differs from the assessor's, as its
    own entry on the rail.

    It was a "Completed" row in "At a glance", which put a date outside the
    one sequence a reader reads dates in. Where it matches the roll the
    "Built" entry already says it, and where a dated entry from a source
    already says the building was completed or built that year, or records
    its construction that year, that entry says it with more; either way this
    stands down. The disagreement itself
    (`completed_conflict`) closes the rail with the other dating notes.
    """
    b = rec.get("building") or {}
    completed = b.get("completed")
    roll = (rec.get("parcel") or {}).get("year_built")
    # A source's 1900 is a date; the roll's is a placeholder, whose entry has
    # stood down for this one (`placeholder_superseded`).
    if not completed or (str(completed) == str(roll) and not is_roll_floor(roll)):
        return []
    key = date_key(str(completed))
    # An entry that year recording the construction itself ("Begun in November
    # 1882 to the design of…") already dates the building, and a bare
    # "Completed." beside it only repeats the year, ahead of the start it ends.
    if any(date_key(e.get("date"))[0] == key[0]
           and (BUILT_EVENT.search(e.get("description") or "")
                or e.get("kind") == "construction")
           for e in history_entries(rec)):
        return []
    labels = {x["id"]: x.get("label") or x.get("name", x["id"])
              for x in rec.get("sources", [])}
    cited = [labels.get(x, x) for x in b.get("sources") or [] if x][:1]
    return [(key,
             f'{indent}  <li class="vtl-item">\n'
             f'{indent}    <div class="vtl-date">{esc(str(completed))}</div>\n'
             f'{indent}    <p class="vtl-desc">Completed.</p>\n'
             + (f'{indent}    <div class="vtl-meta">\n'
                f'{indent}      <span>{esc(cited[0])}</span>\n'
                f'{indent}    </div>\n' if cited else "")
             + f'{indent}  </li>')]


def dating_conflicts(rec: dict) -> list:
    """Disagreements about the building's date, read off the data itself.

    These rendered inside the old `.unknowns` block and are the part of it
    worth keeping: the generic "Not yet documented:" listing was boilerplate,
    but a roll that contradicts Planning — or itself — is a fact the page has
    to state. They read as dating notes, so they close the timeline with the
    rest of its caveats rather than sitting in a box at the foot of the page.
    """
    p = rec.get("parcel") or {}
    hs = rec.get("historic_status") or {}
    out = []
    hy, ry = hs.get("yearbuilt"), p.get("year_built")
    if hy and ry and str(hy) != str(ry) and not is_roll_floor(ry):
        out.append(f"The assessor dates the building to {ry}; Planning's "
                   f"historic resource survey records {hy}.")
    if "vacant lot" in (p.get("property_class") or "").lower() and ry:
        out.append(f"The roll classes this parcel as a vacant lot and also "
                   f"gives it a build year of {ry}.")
    conflict = (rec.get("building") or {}).get("completed_conflict")
    if conflict:
        out.append(str(conflict).strip())
    return out


def timeline_html(rec: dict, indent: str) -> str:
    """The page's one timeline: every dated entry on a single rail, oldest first.

    The year the building went up, its permits and its historical records are
    the same kind of thing to a reader — something that happened here on a date
    — so they share one `.vtl` and interleave by date rather than sitting in
    two rails that each restart the clock.

    No heading. The rail carried a "Permit history" one while it could hold
    nothing else, and it is neither true now (every page with a build year
    opens with it) nor needed: a timeline is self-evident on sight. The name
    stays for screen readers, on `aria-label`.

    One line closes the rail, and it is where the page admits what the rail
    cannot show: the filings left out, then the dating conflicts read off the
    data, then every disagreement `unknowns` records. All of it used to sit in
    a `.unknowns` box at the foot of the page, under a generic listing of what
    the page did not know; issue #118 deleted the listing and moved what was
    left against the dates it disputes. No page is stranded by the move —
    every one of the 480 carrying the key, and of the 921 with a derived
    conflict, has a timeline.
    """
    built = built_item(rec, indent) + completed_item(rec, indent)
    permits, disclosure = permit_items(rec, indent)
    earlier = historical_items(rec, indent) + business_items(rec, indent)
    # `sorted` is stable and `built` leads the list, so the building's own year
    # comes before anything else the same year — a permit filed in the month it
    # was finished, a photograph dated to the year.
    items = [html for _, html in sorted(built + permits + earlier, key=lambda e: e[0])]
    # A conflict reached `building.completed_conflict` and `unknowns` both on
    # 20 pages, and the old block printed it twice. One line makes the repeat
    # obvious, so drop it here rather than reconciling the two keys.
    said, seen = [], set()
    # `building.conflict` is `unknowns` under another spelling, on five pages:
    # a disagreement in the record, stated and left unadjudicated. Same slot,
    # same line.
    #
    # So are `parcel.note` and `assessment.note`, on 47 pages and 19: "the
    # assessor reports 0 stories for this parcel — a data gap, not a
    # measurement", "the most recent roll carrying this parcel is 2018, not
    # 2025". Each says how far to trust a figure the page prints, which is the
    # one thing this line is for, and no key read them. `historic_status.note`
    # is the third of them, on two pages: a parcel inside a district boundary
    # whose classification as a contributing building nobody has established, a
    # Category A status that came from a project-driven evaluation rather than a
    # survey. Same slot, same reason.
    for t in [disclosure, *dating_conflicts(rec),
              (rec.get("building") or {}).get("conflict"),
              (rec.get("parcel") or {}).get("note"),
              (rec.get("assessment") or {}).get("note"),
              (rec.get("historic_status") or {}).get("note"),
              *(rec.get("unknowns") or [])]:
        t = str(t).strip() if t else ""
        if t and t not in seen:
            seen.add(t)
            said.append(t)
    said = " ".join(said)
    tail = (f'{indent}<p class="prose"><small>{esc(said)}</small></p>\n'
            if said else "")
    # The line can outlive the rail. Three pages hold nothing datable and a
    # permit record made entirely of filings the timeline leaves out — a
    # nominal $1 street space, a permit that expired — and a page that prints
    # neither the rail nor the line says DBI holds nothing, which is the one
    # thing it must not say.
    if not items:
        return tail
    return (f'{indent}<ol class="vtl" aria-label="Timeline">\n' + "\n".join(items)
            + f"\n{indent}</ol>\n" + tail)


# --------------------------------------------------------------------------
# Businesses — who has traded from the building's storefront, and since when
# --------------------------------------------------------------------------
# `businesses` is the storefront's history read off the city's register of
# business locations (DATA-SOURCES.md → sf-registered-businesses): one entry
# per trading name at a door, with the date it opened there, the dates it
# changed ownership, and — once it has gone — the date it closed. The ones with
# no `closed` are trading today, and head the page in a panel under the
# heading, because a reader who arrives from a business's map listing has come
# for the business and should not have to scroll past the parcel to find it.
# Everything else about the business is a dated fact, so it goes on the one
# timeline with the permits.
#
# `occupants` is a different thing, read from merchant directories: today's
# hours and a referral offer, replaced wholesale on every refresh. A business
# can be in both.

# The HugeIcons glyph for a business's `kind`, the way `TYPE_ICON` gives one
# for a building type.
KIND_ICON = {
    "Dry cleaner": "hgi-hanger",
    "Laundry": "hgi-hanger",
    "Hotel": "hgi-hotel-bell",
    "Luggage storage": "hgi-luggage-01",
    "Luggage": "hgi-luggage-01",
    "Fitness": "hgi-dumbbell-01",
    "Gym": "hgi-dumbbell-01",
    "Yoga": "hgi-yoga-mat",
    "Coworking": "hgi-office",
    "Office space": "hgi-office",
    "Presale office": "hgi-office",
    "Men's clothing": "hgi-shirt-01",
    "Clothing": "hgi-shirt-01",
    "Mattresses": "hgi-bed",
    "Bedding": "hgi-bed",
    # The kinds merchants/tools/register.py gives a food business.
    "Restaurant": "hgi-restaurant-01",
    "Take-out": "hgi-restaurant-01",
    "Café": "hgi-coffee-01",
    "Bakery": "hgi-croissant",
    "Deli": "hgi-sandwich",
    "Market": "hgi-shopping-basket-01",
    "Juice bar": "hgi-drink",
    "Bar": "hgi-drink",
}
# A food directory writes cuisines, not a kind, and every one of them is a
# place to eat.
CUISINE_ICON = "hgi-restaurant-01"


def kind_icon(kind: str | None) -> str:
    return KIND_ICON.get((kind or "").split(" · ")[0], "hgi-store-01")


def kind_glyph(kind: str | None, icon: str | None = None) -> str:
    """A business kind's glyph, labelled for a screen reader."""
    label = esca(kind or "Business")
    return (f'<i class="hgi-stroke {icon or kind_icon(kind)} type-icon" role="img" '
            f'aria-label="{label}" title="{label}"></i>')


def current_businesses(rec: dict) -> list:
    """The `businesses` entries still trading: those with no `closed` date."""
    return [b for b in rec.get("businesses") or []
            if b.get("name") and not b.get("closed")]


def business_when(iso: str) -> str:
    """A register date, to the month. The register stamps a day, but the day a
    registration took effect is paperwork; the month is what a reader can use,
    and a bare year (a register date of 1 January) stays a year."""
    if re.fullmatch(r"\d{4}-\d{2}(-\d{2})?", iso or ""):
        return MONTHS_LONG[int(iso[5:7]) - 1] + " " + iso[:4]
    return iso or ""


def business_items(rec: dict, indent: str) -> list:
    """`businesses` as `(date_key, html)` items on the timeline: each opening
    and each change of ownership. A closing is not an item — the register
    closes a registration for a sale or a renaming as readily as for a shop
    shutting — so a business simply stops appearing."""
    labels = {s["id"]: s.get("label") or s.get("name", s["id"])
              for s in rec.get("sources", [])}
    items = []
    for b in rec.get("businesses") or []:
        if not b.get("name"):
            continue
        meta = labels.get(b.get("source"), "")
        # Every mention of a business on the rail carries its kind's glyph, as
        # the panel's heading does, so a storefront's run of businesses reads
        # as one thread through the building's other dates.
        glyph = kind_glyph(b.get("kind"))
        events = []
        if b.get("opened"):
            events.append((b["opened"], f"{glyph}{esc(b['name'])} opened here."))
        for when in b.get("ownership_changed") or []:
            events.append((when, f"{glyph}{esc(b['name'])} changed ownership."))
        for when, text in events:
            items.append((date_key(when),
                f'{indent}  <li class="vtl-item">\n'
                f'{indent}    <div class="vtl-date">{esc(business_when(when))}</div>\n'
                f'{indent}    <p class="vtl-desc">{text}</p>\n'
                + (f'{indent}    <div class="vtl-meta">\n{indent}      <span>{esc(meta)}</span>\n'
                   f'{indent}    </div>\n' if meta else "")
                + f'{indent}  </li>'))
    return items


def name_key(name: str) -> str:
    """A business name reduced to letters and digits, to tell whether the
    register and a directory name the same business."""
    return re.sub(r"[^a-z0-9]", "", (name or "").lower().replace("&", "and"))


def trading_rows(rec: dict) -> list:
    """Everything trading here today, as one list: the register's open
    `businesses`, then each `occupants` entry a directory lists. A business both
    name is one row, with the register's kind and date and the directory's
    hours and offer."""
    occ = [o for o in (rec.get("occupants") or []) if o.get("name")]
    by_key = {name_key(o["name"]): o for o in occ}
    rows, used = [], set()
    for b in current_businesses(rec):
        o = by_key.get(name_key(b["name"]))
        if o is not None:
            used.add(id(o))
        rows.append({"name": b["name"], "kind": b.get("kind"),
                     "icon": kind_icon(b.get("kind")),
                     "since": str(b["opened"])[:4] if b.get("opened") else None,
                     "door": b.get("address"), "occ": o})
    for o in occ:
        if id(o) in used:
            continue
        kinds = o.get("kinds") or []
        cuisines = o.get("cuisines") or []
        kind = " · ".join(kinds or cuisines) or None
        icon = (kind_icon(kinds[0]) if kinds else CUISINE_ICON if cuisines
                else "hgi-store-01")
        rows.append({"name": o["name"], "kind": kind, "icon": icon, "since": None,
                     "door": o.get("listed_address"), "occ": o})
    return rows


def business_heading_html(r: dict) -> str:
    """The `<h1>` of a page headed by its one business: the kind's glyph, then
    the name, the shape `heading_html` gives a named building."""
    return (f'<h1 class="named">{kind_glyph(r["kind"], r["icon"])}{esc(r["name"])}</h1>')


def business_mode(rec: dict) -> str | None:
    """How a page presents what trades there, by how many businesses and
    doors it has.

    - "heading": one business on a page for one address. The page is as close
      to the business's own page as it gets: its name is the heading, with its
      kind's glyph, and what would be its panel sits under the heading.
    - "panel": one business on a page spanning several numbers. The building
      keeps the heading, and the business gets a panel saying which door.
    - "occupants": several businesses, in one "Current occupants" panel.
    """
    rows = trading_rows(rec)
    if not rows:
        return None
    if len(rows) > 1:
        return "occupants"
    return "panel" if "–" in page_title(rec).split(" ", 1)[0] else "heading"


def business_parts(r: dict, rec: dict, pad: str) -> tuple[str, str, str | None]:
    """One business's muted line, its hours speclist and the date those hours
    were read (None where it publishes none), at `pad`'s indent."""
    o = r["occ"] or {}
    meta = " · ".join(x for x in (r["kind"] or "", f"since {r['since']}" if r["since"] else "") if x)
    specs = []
    if o.get("unit"):
        specs.append(("ic-home", "Unit", esc(o["unit"])))
    hours = hours_rows(o.get("opening_hours"))
    specs += [("ic-clock", k, ", ".join(f"<span>{esc(x)}</span>" for x in v))
              for k, v in hours]
    body = "".join(
        f'{pad}  <div class="spec">{icon_html(i)}'
        f'<span class="spec-k">{esc(k)}</span>'
        f'<span class="spec-v">{v}</span></div>\n' for i, k, v in specs)
    src = {x["id"]: x for x in rec.get("sources") or []}.get(o.get("source")) or {}
    # The date is the hours' — it is shown because hours drift — so a business
    # publishing none carries none.
    when = src["retrieved"] if (src.get("retrieved") and hours) else None
    return ((f'{pad}<p class="business-meta">{esc(meta)}</p>\n' if meta else ""),
            (f'{pad}<dl class="speclist">\n{body}{pad}</dl>\n' if body else ""),
            when)


def business_offers(r: dict) -> list:
    o = r["occ"] or {}
    return [sid for sid in [o.get("source"), *(o.get("also_listed_by") or [])]
            if sid in REFERRALS]


def business_card_html(rec: dict, indent: str) -> str:
    """One business trading here today, under the heading, in the shape
    `business_mode` picks ("heading" or "panel"; several go to the aside, in
    `occupants_panel_html`). A reader who arrives from a business's map listing
    came for the business, so it sits above the parcel's figures, not in the
    aside.

    Two sources feed it and a reader sees one list: the register's open
    `businesses` (what the business is and the year it opened here) and the
    merchant directories' `occupants` (today's hours, and the directory's
    referral offer). Kind glyphs go on page headings only, never in a panel.
    """
    mode = business_mode(rec)
    if mode not in ("heading", "panel"):
        return ""
    return business_html(rec, indent, mode)


def occupants_panel_html(rec: dict, indent: str) -> str:
    """Several businesses: the "Current occupants" panel, which heads the
    aside beside the timeline rather than the hero (Stan, 2026-11-18)."""
    if business_mode(rec) != "occupants":
        return ""
    return business_html(rec, indent, "occupants")


def business_html(rec: dict, indent: str, mode: str) -> str:
    rows = trading_rows(rec)
    title = page_title(rec)
    lead = re.sub(r"^(\d+\w*)–\S+", r"\1", title)
    if mode in ("heading", "panel"):
        r = rows[0]
        inner = indent + "  "
        meta, specs, when = business_parts(r, rec, inner)
        tail = ((f'{inner}<p class="occupant-updated">Last updated {esc(long_date(when))}</p>\n'
                 if when else "")
                + "".join(offer_html(sid, [r["occ"]], inner) for sid in business_offers(r)))
        if mode == "heading":
            # The business is the heading, so this is its panel without the
            # panel: what it is, its hours and its offer, straight under the
            # line that gives the address.
            return (f'{indent}<div class="business-info">\n{meta}{specs}{tail}{indent}</div>\n')
        return (f'{indent}<section class="panel panel-business" aria-label="{esca(r["name"])}">\n'
                f'{inner}<p class="business-label">At {esc(r["door"] or lead)}</p>\n'
                f'{inner}<h2>{esc(r["name"])}</h2>\n{meta}{specs}{tail}'
                f'{indent}</section>\n')
    # Several businesses: one panel, one group each. An offer or a read date
    # only one of them has earned sits inside that group, so neither reads as a
    # neighbour's; one they all share closes the panel (see shared/BLOCKS.md →
    # Current occupant).
    here = {title, lead}
    heads, dates, offers = [], [], {}
    for r in rows:
        meta, specs, when = business_parts(r, rec, indent + "    ")
        door = r["door"] if r["door"] and r["door"] not in here else None
        heads.append(f'{indent}  <div class="business">\n'
                     f'{indent}    <h3>{esc(r["name"])}</h3>\n'
                     + (f'{indent}    <p class="business-at">{esc(door)}</p>\n' if door else "")
                     + meta + specs)
        dates.append(when)
        for sid in business_offers(r):
            offers.setdefault(sid, []).append(r["occ"])
    solo = {sid for sid, listed in offers.items() if len(listed) == 1}
    dated = [d for d in dates if d]
    per_group = bool(dated) and (len(dated) != len(rows) or len(set(dated)) > 1)
    blocks = []
    for r, head, when in zip(rows, heads, dates):
        mine = [sid for sid in business_offers(r) if sid in solo]
        blocks.append(head
                      + (f'{indent}    <p class="occupant-updated">Last updated '
                         f'{esc(long_date(when))}</p>\n' if per_group and when else "")
                      + "".join(offer_html(sid, offers[sid], indent + "    ") for sid in mine)
                      + f'{indent}  </div>\n')
    tail = ""
    if dated and not per_group:
        tail += (f'{indent}  <p class="occupant-updated">Last updated '
                 f'{esc(long_date(max(dated)))}</p>\n')
    for sid, listed in offers.items():
        if sid not in solo:
            tail += offer_html(sid, listed, indent + "  ")
    return (f'{indent}<section class="panel panel-business panel-occupants" aria-label="Current occupants">\n'
            f'{indent}  <p class="business-label">Current occupants</p>\n'
            + "".join(blocks) + tail + f'{indent}</section>\n')


# The three parts of the roll's secured value, in the order the pie draws them
# clockwise from twelve o'clock. Each part is told apart by its fill pattern,
# not a hue: the pie is one muted ink, so it sits under the tags at the weight
# of a fact rather than shouting in brick and blue. `site.css` styles the
# pattern marks (`.pie-ink`), so both themes follow.
VALUE_PARTS = (
    ("Land", "assessed_land_value", "pie-solid"),
    ("Improvements", "assessed_improvement_value", "pie-hatch"),
    ("Fixtures", "assessed_fixtures_value", "pie-dots"),
)
# One `<defs>` per page: an address page prints a single value figure, so the
# ids cannot collide. userSpaceOnUse, so the key's swatches (whose viewBox is
# sized to match the pie's scale) show the same hatch spacing as the slices.
PIE_DEFS = (
    '<defs>'
    '<pattern id="pie-hatch" patternUnits="userSpaceOnUse" width=".09" height=".09" '
    'patternTransform="rotate(45)"><rect class="pie-ink" width=".03" height=".09"/></pattern>'
    '<pattern id="pie-dots" patternUnits="userSpaceOnUse" width=".09" height=".09">'
    '<circle class="pie-ink" cx=".045" cy=".045" r=".022"/></pattern>'
    '</defs>')


def pie_slice_d(start: float, frac: float) -> str:
    """The SVG path of one slice of a unit pie centred on 0,0, starting
    `start` of the way round from twelve o'clock and spanning `frac`."""
    if frac >= 0.9999:
        return "M0,-1A1,1 0 1,1 0,1A1,1 0 1,1 0,-1Z"
    def pt(t):
        a = 2 * math.pi * t
        return f"{math.sin(a):.4f},{-math.cos(a):.4f}"
    large = 1 if frac > 0.5 else 0
    return f"M0,0L{pt(start)}A1,1 0 {large},1 {pt(start + frac)}Z"


def value_figure_html(rec: dict, indent: str) -> str:
    """The assessed value as a pie under the hero's tags, its key stacked to
    the right: land, improvements and — where the roll has any — fixtures,
    then the total of all three. Fixtures are the roll's third secured column,
    taxed like the other two: near zero on a house, close to the improvements
    on an office building like 128 King Street."""
    a = rec.get("assessment", {})
    if not a.get("assessed_land_value") or not a.get("assessed_improvement_value"):
        return ""
    parts = [(label, a[key], fill) for label, key, fill in VALUE_PARTS if a.get(key)]
    total = sum(v for _, v, _ in parts)
    # The key reads as a column sum: a plus before the last part, a rule
    # over the total.
    slices, rows, at = [], [], 0.0
    for i, (label, v, fill) in enumerate(parts):
        op = "+" if i == len(parts) - 1 else ""
        frac = v / total
        pct = round(frac * 100, 1)
        slices.append(
            f'<path class="pie-slice {fill}" d="{pie_slice_d(at, frac)}" '
            f'data-tip="{label} · ${v:,} · {pct}%" '
            f'aria-label="{label}, ${v:,}, {pct} percent"/>')
        rows.append(
            f'{indent}      <div class="pie-row"><svg class="pie-swatch" viewBox="0 0 .3 .3" '
            f'aria-hidden="true"><rect class="pie-slice {fill}" width=".3" height=".3"/></svg>'
            f'<span>{label}</span><i class="pie-op" aria-hidden="true">{op}</i>'
            f'<b>${v:,}</b></div>\n')
        at += frac
    # No panel chrome and no heading: the key names every part and the total,
    # and the Sources footer names the roll.
    return (
        f'{indent}<ktp-figure class="pie-figure pie-rows-{len(parts) + 1}">\n'
        f'{indent}  <div class="pie-box"><svg class="pie" viewBox="-1.02 -1.02 2.04 2.04" role="group" '
        f'aria-label="Assessed value breakdown">{PIE_DEFS}{"".join(slices)}</svg></div>\n'
        f'{indent}  <div class="pie-key">\n'
        + "".join(rows)
        + f'{indent}      <div class="pie-row pie-total"><span>Total assessed</span>'
        f'<b>${total:,}</b></div>\n'
        f'{indent}  </div>\n'
        f'{indent}</ktp-figure>\n')


def narrative_html(rec: dict, indent: str) -> tuple:
    """(lead, sections) — the page's prose, rendered verbatim from `narrative`.

    Returned as two pieces because they belong in different places: the lead sits
    under the hero, the sections after the timeline.
    """
    n = rec.get("narrative") or {}
    lead = ""
    if n.get("lead"):
        paras = "\n".join(f'  <p class="lead">{esc(p)}</p>'
                          for p in n["lead"].split("\n") if p.strip())
        lead = paras + "\n"
    out = []
    for s in n.get("sections") or []:
        body = "\n".join(f'{indent}<p class="prose">{esc(p)}</p>'
                         for p in (s.get("body") or "").split("\n") if p.strip())
        out.append(f'{indent}<div class="section-head"><span class="ic ic-link"></span>'
                   f'<h2>{esc(s["heading"])}</h2></div>\n{body}\n')
    if n.get("community_note"):
        out.append(f'{indent}<div class="community-note">'
                   f'<p>{esc(n["community_note"])}</p></div>\n')
    return lead, "\n".join(out)


def history_entries(rec: dict) -> list:
    """Every dated historical entry the page carries, in one list.

    Issue #148 migrated the seventeen Corbett Heights pages that used to carry
    their dated history under `building_history.events` into `historical_record`
    proper, so this is just an alias now — kept because callers read it for
    what the rail is *about*, not for the key name.
    """
    return rec.get("historical_record") or []


# What a description's opening says that the date beside it already says.
DATE_LEAD = re.compile(
    r"(?:In|By|On)\s+(?P<when>(?:(?P<d1>\d{1,2})\s+)?(?:(?P<mon>[A-Z][a-z]{2,8})\.?\s+)?"
    r"(?:(?P<d2>\d{1,2}),\s+)?(?P<y>\d{4})),?\s+(?P<rest>[A-Za-z\"“'‘].*)", re.S)
DATE_VERB = re.compile(
    r"(?P<verb>Built|Completed|Designed|Erected|Constructed|Remodell?ed|Opened|"
    r"Founded|Photographed|Bought|Sold|Moved|Demolished)\s+(?:in\s+)?(?P<y>[\d–-]+)"
    r"(?=[.,;]|\s+(?:by|for|with|as|on|at|from|and)\b)")
NOT_A_LEAD = re.compile(r"(?:and|or|to|through|until|when|-|–)\b", re.I)


def drop_repeated_date(desc: str, when: str) -> str:
    """A description that opens on the date its rail entry already shows,
    without it.

    "By 1900 the barn had been rebuilt" under a 1900 date says the year twice
    in one glance, and so does "Built in 1924 with three storefronts" under
    1924. Only the opening is read, and only where the date the reader sees
    already says everything the phrase does: "In September 1906" stays under
    a bare 1906, and a date woven into the sentence further on is the
    sentence's, not a label's.
    """
    key = date_key(when)
    if not desc or key[0] == 9999:
        return desc
    m = DATE_LEAD.match(desc)
    if m and int(m["y"]) == key[0] and not NOT_A_LEAD.match(m["rest"]):
        mon = MONTH_NUM.get((m["mon"] or "").lower(), 0)
        day = int(m["d1"] or m["d2"] or 0)
        if (m["mon"] and not mon) or (mon and mon != key[1]) or (day and day != key[2]):
            return desc
        rest = m["rest"]
        return rest[0].upper() + rest[1:]
    m = DATE_VERB.match(desc)
    shown = when.strip() if re.fullmatch(r"\d{4}(?:[–-]\d{2,4})?", when.strip()) else str(key[0])
    if m and m["y"] == shown:
        # "Built in 1908, in what is now…" keeps no comma once the year goes.
        return m["verb"] + re.sub(r"^,(?=\s)", "", desc[m.end():])
    return desc


def historical_items(rec: dict, indent: str) -> list:
    """`historical_record` as `(date_key, html)` items for the page's timeline.

    One dated fact per entry, from a historical source rather than a city
    dataset. It is a timeline entry, not prose, so a page that gains three of
    these gains no paragraphs — and no second rail either: they take their
    place among the permits in date order.

    An entry's `source` may be a list where one dated event left several
    records — the assessor shot four negatives of a corner parcel on the same
    afternoon, one per street number. That is one thing that happened here, so
    it is one item; the records are cited side by side on it, each labelled
    with the address it was filed under. Never one item per record: a reader
    scanning the rail should not meet the same date twice.
    """
    entries = history_entries(rec)
    if not entries:
        return []
    # `label` is the short form a timeline entry cites; the full citation is in
    # the Sources footer, and repeating it under every item would swamp them.
    labels = {s["id"]: s.get("label") or s.get("name", s["id"])
              for s in rec.get("sources", [])}
    # A photograph is an item the reader can go and look at, so its meta links
    # to the record the way a permit's links to the permit. Other historical
    # entries cite a document *about* the building; that is attribution, and
    # attribution lives in the Sources footer.
    urls = {s["id"]: s["query"] for s in rec.get("sources", []) if s.get("query")}
    # `title` distinguishes co-dated records of one event — the street number
    # each negative was filed under.
    titles = {s["id"]: s["title"] for s in rec.get("sources", []) if s.get("title")}
    items = []
    for e in entries:
        cited = e.get("source")
        cited = [s for s in (cited if isinstance(cited, list) else [cited]) if s]
        meta = labels.get(cited[0], cited[0]) if cited else ""
        # An item-level record in an image catalogue: the citation is one
        # record with its own URL, so the label is a link to it. A
        # postcard is the same shape as a photograph here — a catalogued
        # item, not a document a page cites a passage of.
        photo = e.get("kind") in ("photograph", "postcard")
        if len(cited) > 1:
            # Shared label once, then one link per record — the shape a permit
            # item already uses, a span of context followed by its links.
            links = "".join(
                f'{indent}      <a href="{esca(urls[s])}">'
                f'{esc(titles.get(s) or labels.get(s, s))}</a>\n'
                for s in cited if s in urls)
            row = f'{indent}      <span>{esc(meta)}</span>\n' + links
        else:
            href = urls.get(cited[0]) if (photo and cited) else None
            row = (f'{indent}      <a href="{esca(href)}">{esc(meta)}</a>\n' if href
                   else f'{indent}      <span>{esc(meta)}</span>\n')
        desc = esc(drop_repeated_date(e.get("description", ""), str(e.get("date", ""))))
        # What the record stated about the site beyond the fact itself — the lot
        # as the contract gave it, the corner it named. REFERENCE.md has always
        # listed these as legitimate entry keys and nothing rendered them, so a
        # contract's own dimensions reached no reader. Ten entries carry one.
        for label, key in (("Site as recorded", "site_as_recorded"),
                           ("Lot as recorded", "lot_as_recorded"),
                           ("Cross streets", "cross_streets")):
            val = e.get(key)
            if val:
                desc += f" {esc(label)}: {esc(str(val).rstrip('.'))}."
        # A news entry is the article's headline, the outlet and the date, and
        # nothing else: we never restate a living outlet's reporting in our own
        # words, so it carries `headline`/`outlet`/`url` in place of a
        # `description`, and the outlet's name is the link. That leaves nothing
        # for a meta row to say — the citation is already the whole entry — so
        # the row is dropped rather than repeating the label underneath it.
        if e.get("headline"):
            desc = f'<em>{esc(e["headline"])}</em>'
            if e.get("outlet") and e.get("url"):
                desc += f' — <a href="{esca(e["url"])}">{esc(e["outlet"])}</a>'
            meta = ""
        summary = (f'{indent}    <p class="vtl-desc"><b>{esc(e["summary"])}</b></p>\n'
                   if e.get("summary") else "")
        when = e.get("date", "")
        key = date_key(when)
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", when or ""):
            when = long_date(when)
        # A source that knows the month but not the day — a directory issue, a
        # water-service record read to the month — writes `1896-10`, and until
        # this branch existed the rail printed that string raw beside a
        # "August 24, 1896" formatted from the line above it.
        elif re.fullmatch(r"\d{4}-\d{2}", when or ""):
            when = MONTHS_LONG[int(when[5:7]) - 1] + " " + when[:4]
        items.append((key,
            f'{indent}  <li class="vtl-item">\n'
            f'{indent}    <div class="vtl-date">{esc(when)}</div>\n'
            f'{summary}'
            f'{indent}    <p class="vtl-desc">{desc}</p>\n'
            + (f'{indent}    <div class="vtl-meta">\n' + row
               + f'{indent}    </div>\n' if meta else "")
            + f'{indent}  </li>'))
    return items


# What the California Historical Resource Status Codes the surveys actually use
# mean, in the wording the pages that carried these rows by hand already used.
# Only the codes the corpus contains are here: an unlisted code renders bare
# rather than guessing, which is the same thing the hand-written pages did with
# 6L and 6Z.
CR_STATUS_MEANING = {
    "3CS": "may be eligible for the California Register",
    "3S": "potential National Register or City Landmark",
}


def survey_entry_description(s: dict) -> str | None:
    """What a survey's inventory rows call the building, deduplicated.

    A survey that reached two structures on one parcel — a church and its
    rectory — has a row for each, and both descriptions belong. A survey that
    listed the same building twice under two street numbers has one.
    """
    seen = []
    for e in s.get("entries") or []:
        d = (e or {}).get("description")
        if d and d not in seen:
            seen.append(d)
    return "; ".join(seen) or None


def cr_status(code) -> str | None:
    """A California Register status code, expanded where we know the wording."""
    if not code:
        return None
    code = str(code).strip()
    meaning = CR_STATUS_MEANING.get(code)
    return f"{code} — {meaning}" if meaning else code


def survey_panel_html(rec: dict, indent: str) -> str:
    """`historic_survey` — what the historic resources surveys found here.

    One panel per survey, in the order the page lists them, because a heading
    names one survey and its rows are that survey's findings. Two surveys reach
    the same building often enough to plan for it — the Transit Center area sits
    inside Central SoMa, and the 1990 unreinforced-masonry survey crosses nearly
    all of them — and while this held a single object, the second survey to
    arrive either overwrote the first or was written into its panel under the
    first's name. Both lose the fact.

    Spec rows, not prose: a status code, a rating, the earlier surveys that
    looked at the building. Where a survey's own APN disagrees with the
    city's, both are shown and neither is adjudicated. The address a survey
    used is not a row: it is one of the building's addresses, and is listed
    with them (see `surveyed_addresses`).
    """
    ctype = construction(rec)
    return "".join(one_survey_panel_html(s, indent, ctype) for s in surveys_of(rec))


PROVENANCE_ONLY = re.compile(r"From the survey's appendix table[^.]*\.")


def one_survey_panel_html(s: dict, indent: str, ctype: str = "") -> str:
    rows = []
    for icon, key, val in (
            # Not every survey assigns a status code. A CEQA-era evaluation
            # states an eligibility finding in words instead, and that finding
            # is the point of the page's citation — it belongs in a row, not
            # buried in the note under it.
            ("ic-permit", "Survey finding", s.get("finding")),
            # How the survey itself described the building — "Classical Revival
            # mixed-use commercial and residential building". It sits in
            # `entries`, the survey's own inventory rows, which the panel
            # otherwise has no reason to open: everything else in a row is the
            # address and APN the survey used, and those have rows already.
            ("ic-home", "Described as", survey_entry_description(s)),
            # `cr_status_code` is the Bayview Area B survey's spelling of the
            # same fact. The 156 pages carrying it use it *instead* of
            # `proposed_status_code` — never alongside — so one row serves
            # both, and the panel heading already names which survey said it.
            ("ic-permit", "Status code",
             s.get("proposed_status_code") or cr_status(s.get("cr_status_code"))),
            ("ic-permit", "Prior status code", s.get("prior_status_code")),
            ("ic-plan", "Article 11 rating", s.get("proposed_article11_rating")),
            ("ic-plan", "Current Article 11 rating", s.get("current_article11_rating")),
            ("ic-pin", "Eligible district", s.get("eligible_district")),
            ("ic-pin", "Within district", s.get("existing_district")),
            ("hgi-court-house", "Style", s.get("style")),
            # A survey that attributes the building to an architect or a builder
            # is stating a finding, not repeating `building.architect` — 32 pages
            # carried the builder key with nowhere to render it before the row
            # existed, and 15 more were written with the `_as_surveyed` spellings
            # that no row read at all.
            ("ic-ruler", "Architect as surveyed",
             s.get("architect_as_surveyed") or s.get("architect")),
            ("hgi-labor", "Builder as surveyed",
             s.get("builder") or s.get("builder_as_surveyed")),
            # Construction is a hero tag. A survey's frame shows here only
            # where it disagrees with that tag — never state a fact twice.
            ("hgi-crane-tower", "Construction",
             s.get("frame") if (s.get("frame") or "").lower() != ctype.lower() else None),
            ("ic-layers", "Integrity", s.get("physical_integrity")),
            ("ic-calendar", "Year built as surveyed", s.get("year_built_as_surveyed")),
            ("ic-pin", "Parcel as surveyed", s.get("apn_as_surveyed"))):
        if val:
            rows.append((icon, key, str(val)))
    # `prior_surveys` is the Area B survey's spelling for what the surveys
    # before it had said. Two of its ratings are deliberately not rows: the
    # survey gives no scale for the Carey & Company or UMB numbers, says so in
    # `rating_note`, and the pages written by hand showed neither.
    prior = s.get("prior_surveys") or {}
    dcp_1976 = s.get("dcp_1976_survey")
    if not dcp_1976 and prior.get("survey_1976_rating") is not None:
        dcp_1976 = f"rated {prior['survey_1976_rating']} of 5"
    for key, val in (("Here Today (1968)",
                      s.get("here_today_page") or prior.get("here_today")),
                     ("1976 architectural survey", dcp_1976),
                     ("Unreinforced masonry survey", s.get("umb_survey")),
                     ("Heritage rating", s.get("heritage_rating"))):
        if val:
            rows.append(("ic-check", key, "Listed" if val is True else str(val)))
    # A status code is opaque on its own, so the code key the survey prints
    # alongside its findings is carried under the list.
    meaning = s.get("status_code_meaning")
    if meaning and not meaning.endswith("."):
        meaning += "."
    footnote = " ".join(x for x in (meaning, s.get("cr_status_note"), s.get("note")) if x)
    # Some surveys record nothing codeable about a building and still say
    # something worth keeping — that its address was numbered differently when
    # it went up, or that the report contradicts itself about which building
    # this is. A note on its own is a finding; dropping the panel loses it.
    # Not so a note that only says where in the survey the building appears —
    # the 1990 unreinforced-masonry survey's "From the survey's appendix
    # table…" — which the Sources list already cites. Alone, it is no panel.
    if not (rows or footnote) or (not rows and PROVENANCE_ONLY.fullmatch(footnote)):
        return ""
    body = "\n".join(
        f'{indent}    <div class="spec">{icon_html(i)}'
        f'<span class="spec-k">{esc(k)}</span>'
        f'<span class="spec-v">{esc(v)}</span></div>' for i, k, v in rows)
    specs = f'{indent}  <dl class="speclist">\n{body}\n{indent}  </dl>\n' if rows else ""
    note = (f'{indent}  <p class="prose"><small>{esc(footnote)}</small></p>\n'
            if footnote else "")
    return (f'{indent}<section class="panel">\n'
            f'{indent}  <h3>{esc(s.get("survey", "Historic resources survey"))}</h3>\n'
            f'{specs}'
            f'{note}'
            f'{indent}</section>\n')


def open_space_panel_html(rec: dict, indent: str) -> str:
    """The city's privately-owned-public-open-space record, as a sidebar panel.

    Each space is its own panel: 345 California has three, and a reader needs to
    know that the plaza is open at all times while the snippets are not.
    """
    out = []
    for s in rec.get("public_open_space") or []:
        rows = []
        for icon, key, val in (
                ("ic-home", "Type", s.get("type")),
                ("ic-clock", "Hours", s.get("hours")),
                ("ic-pin", "Where", s.get("location")),
                ("ic-home", "Seating", s.get("seating")),
                ("ic-value", "Food service", s.get("food_service")),
                ("ic-help", "Restrooms", s.get("restrooms")),
                ("ic-ruler", "Step-free access", s.get("accessibility")),
                ("ic-plan", "Landscaping", s.get("landscaping")),
                ("ic-check", "Signage", s.get("signage")),
                ("ic-link", "Amenities", s.get("amenities")),
                ("ic-ruler", "Designer", s.get("designer")),
                ("ic-calendar", "Required from", s.get("established"))):
            if val not in (None, ""):
                rows.append((icon, key, val))
        if not rows:
            continue
        body = "\n".join(
            f'{indent}    <div class="spec">{icon_html(i)}'
            f'<span class="spec-k">{esc(k)}</span>'
            f'<span class="spec-v">{esc(v)}</span></div>' for i, k, v in rows)
        heading = s.get("name") or "Public open space"
        out.append(f'{indent}<section class="panel">\n'
                   f'{indent}  <h3>{esc(heading)}</h3>\n'
                   f'{indent}  <dl class="speclist">\n{body}\n{indent}  </dl>\n'
                   f'{indent}</section>\n')
    return "".join(out)


def public_art_html(rec: dict, indent: str) -> str:
    """The works the 1% art requirement put on this parcel, one list item each."""
    works = rec.get("public_art") or []
    if not works:
        return ""
    items = []
    for w in works:
        title = w.get("title") or f"Untitled {(w.get('type') or 'work').lower()}"
        label = f"{title} — {w['artist']}" if w.get("artist") else title
        link = w.get("artist_link")
        head = (f'<a href="{esca(link)}">{esc(label)}</a>' if link else esc(label))
        # The inventory's own phrasing, joined; a trailing "p.m." already ends
        # the sentence, so don't add a second full stop after it.
        bits = [b for b in (w.get("medium"), w.get("location"), w.get("access")) if b]
        hook = "; ".join(b.rstrip() for b in bits)
        if hook:
            hook = hook[0].upper() + hook[1:] + ("" if hook.endswith(".") else ".")
        # A researched installation date and description go on their own line —
        # the inventory's spec line and the work's own story read as two things.
        second = " ".join(x for x in (
            f"Installed {w['installed']}." if w.get("installed") else "",
            w.get("detail") or "",
            # Where a source and the city's inventory disagree about a title or
            # a credit, say so — don't quietly pick one.
            w.get("title_note") or "", w.get("artist_note") or "") if x).strip()
        tail = (f'<br>\n{indent}    <span class="hook">{esc(second)}</span>'
                if second else "")
        items.append(f'{indent}  <li>{head}<br>\n'
                     f'{indent}    <span class="hook">{esc(hook)}</span>{tail}</li>')
    return (f'{indent}<div class="section-head"><span class="ic ic-plan"></span>'
            f'<h2>Public art</h2></div>\n'
            f'{indent}<ul class="place-list">\n' + "\n".join(items)
            + f'\n{indent}</ul>\n')


def with_note(value, note) -> str | None:
    """A spec row's value and the sentence qualifying it, in one row.

    `building` records "an architect was engaged, not named" and "the same
    contractor also built 100-102 Corbett Avenue" as `architect_note` and
    `builder_note` beside the field they qualify — sometimes instead of it,
    where the record names no one. Neither is a fact that earns a label of its
    own, and neither is a disagreement, so neither belongs on the line closing
    the timeline: they ride in the row they qualify, or become it.
    """
    parts = [str(x).strip() for x in (value, note) if x]
    return " — ".join(parts) or None


def narrative_text(rec: dict) -> str:
    """Every word of the page's own prose, run together.

    Used to ask whether a structured fact is already stated in a sentence, so
    the block carrying it can stand down rather than say it twice.
    """
    n = rec.get("narrative") or {}
    bits = [n.get("lead") or "", n.get("community_note") or ""]
    for sec in n.get("sections") or []:
        bits += [sec.get("heading") or "", sec.get("body") or ""]
    return " ".join(bits)


def residents_panel_html(rec: dict, indent: str) -> str:
    """`notable_residents` — documented past residents, one spec row each.

    The name is the row's key and the period its value; a claim the source
    gives no dates for says so rather than leaving the row half empty. The
    `detail` behind each claim is not repeated here — the Sources footer
    carries the citation, and a page with more to say says it in `narrative`.

    Which is why a resident the page's own prose already names is skipped.
    Seventeen of the eighteen pages carrying this key were written before the
    panel existed and put the person in their `lead`; rendering both would
    state the fact twice, which the page contract forbids. Only 737 Buena
    Vista Avenue West, whose lead names nobody, has a panel to render — and
    the check was run over all eighteen to confirm the split is that clean.
    """
    prose = narrative_text(rec)
    rows = [r for r in (rec.get("notable_residents") or [])
            if r.get("name") and r["name"] not in prose]
    if not rows:
        return ""
    body = "\n".join(
        f'{indent}    <div class="spec"><span class="ic ic-home"></span>'
        f'<span class="spec-k">{esc(r["name"])}</span>'
        f'<span class="spec-v">{esc(r.get("period") or "Undated")}</span></div>'
        for r in rows)
    return (f'{indent}<section class="panel">\n'
            f'{indent}  <h3>Notable residents</h3>\n'
            f'{indent}  <dl class="speclist">\n{body}\n{indent}  </dl>\n'
            f'{indent}</section>\n')


# Ordering-app referral offers, keyed by the `source` id an `occupants` entry
# cites. The offer is the source's, not the merchant's: an entry shows it only
# when the source it came from is listed here, so a merchant added later from a
# directory with no referral programme never inherits one. Bites' link opens
# the app, not the merchant's menu — there is no per-merchant deep link — so its
# `note` says so rather than implying one. A row without a `note` prints none: a
# Momence referral is per host, so each studio is its own source id and its link
# opens that studio's own sign-up, which the button already says.
#
# `offer` and `note` are the only prose on an address page a reader takes as
# ours rather than the city's, and they are read by someone deciding whether to
# click. So they are written short and plain, and every row here is the pattern:
# `offer` is a verb and an amount ("Get $10 credit at Instacart", "Get a free
# month at FITNESS SF"); `note` is "Referral link." or "Referral code." and then
# at most two short imperative sentences saying what the reader does ("Sign up
# and then search for this hotel."). No em-dash asides, no clause explaining why
# the programme behaves as it does, no sentence whose subject is the link. What
# a row needs explained goes in merchants/AGENTS.md's source table, where the
# next agent reads it, not onto fifty pages.
#
# `code` is the second shape an offer comes in. Some programmes — Insomnia
# Cookies' — hand out a code rather than a link that carries it, and nothing
# claims it for the reader: they type it into a field themselves. So the row
# carries both, `code` for the string and `url` for the merchant's own address.
# The block then inverts: the code is what earns the offer, so it takes the
# accent and states the offer inside its own box, and the link drops to an
# ordinary one beneath it. A row with a `code` always carries a `note` too,
# because an offer nothing applies for the reader has to say who does.
REFERRALS = {
    "away": {
        "url": "https://referrals.awaytravel.com/away482479",
        "offer": "Get $40 off at Away",
        "app": "Away",
    },
    "bites": {
        "url": "https://withbites.com/invite/5570dec6-e5a7-49f3-9d2c-fa4e12788c9d",
        "offer": "Get $5 off your first Bites order",
        "app": "Bites",
        "note": "Referral link. It opens Bites, where you can search for {which}.",
    },
    "blackbird": {
        # The issue said "$20 after first purchase"; the referral link's own
        # landing page states the reward as "2,000 $FLY" and, right under it,
        # "(2,000 Fly is equivalent to $20 USD)" — so the page confirms the
        # issue's dollar figure, and the row states it in dollars rather than
        # a currency a reader has never heard of.
        "url": "https://app.blackbird.xyz/r/bb-98v7tj",
        "offer": "Get $20 at Blackbird",
        "app": "Blackbird",
        "note": "Referral link. Blackbird is mobile-only — download the app, then check in at this restaurant.",
    },
    "bonobos": {
        "url": "https://fbuy.io/bonobos/stanford",
        "offer": "Get 25% off at Bonobos",
        "app": "Bonobos",
    },
    "bounce": {
        # The issue said "Give $5 get $5"; Bounce's own promo-code page says the
        # friend gets $5 off a first booking, which is the reader's half and
        # agrees. The minimum booking that earns it is in merchants/AGENTS.md,
        # not on fifty pages.
        "url": ("https://bounce.com/s/settings/referral-code-received"
                "?utm_source=referrer_link&coupon=BOUNCE-N2182HCCD"),
        "offer": "Get $5 off your first Bounce booking",
        "app": "Bounce",
        "note": "Referral link. Sign up and then book this spot.",
    },
    "brooklinen": {
        "url": "https://rwrd.io/k7ow0kp?c",
        "offer": "Get $25 off at Brooklinen",
        "app": "Brooklinen",
    },
    "casper": {
        "url": "https://rwrd.io/ref_YUMLWET?c",
        "offer": "Get 30% off at Casper",
        "app": "Casper",
    },
    "crumbl": {
        "url": "https://cmbl.co/RZ6XAQU99O8G",
        "offer": "Join Crumbl Rewards and earn Crumbs on every order",
        "app": "Crumbl",
        "note": ("Referral link. It opens the Crumbl app at the invite, not "
                 "this bakery's own page."),
    },
    "fitnesssf": {
        "url": "https://join.fitnesssf.com/?m=0bcaa244-52f7-472f-806d-0e517436edb0",
        "offer": "Get a free month at FITNESS SF",
        "app": "FITNESS SF",
    },
    "hoteltonight": {
        # The issue said "Give $25 / Get $25"; the invite page itself says up
        # to $50 back on a first booking, and the page is what the reader gets.
        "url": "https://www.hoteltonight.com/invite/SROSENTHAL7",
        "offer": "Get up to $50 back on your first HotelTonight booking",
        "app": "HotelTonight",
        "note": "Referral link. Sign up and then search for this hotel.",
    },
    "insomniacookies": {
        "url": "https://insomniacookies.com/",
        "offer": "Get 100 points at Insomnia Cookies",
        "app": "Insomnia Cookies",
        "code": "Stanft6246",
        "note": ("Referral code. Type it into the “Referral code "
                 "(optional)” field when you create an Insomnia Cookies "
                 "account."),
    },
    "instacart": {
        # The issue said "$10 / $10"; the referral link's own landing modal says
        # "You got $10 referral credit!" over "$10 off", which is the page the
        # reader lands on, so the two agree. The link opens the home page rather
        # than the shop — only the home page honours the code — which is what
        # the `note` is for, the way HotelTonight's is.
        "url": "https://www.instacart.com/?code=SROSENTHAL1F3D5",
        "offer": "Get $10 credit at Instacart",
        "app": "Instacart",
        "note": "Referral link. Sign up and then shop this store.",
    },
    "momence-folk-yoga": {
        "url": "https://momence.com/sign-up/member?hostId=35337&ref=f11db7945aa1e9ae718b1e8e6fa2c3f6",
        "offer": "Get $10 credit at Folk Yoga",
        "app": "Momence",
    },
    "momence-haum-studios": {
        "url": "https://momence.com/sign-up/member?hostId=5610&ref=1ffe67934a48391e4d94df8104c216fa",
        "offer": "Get a free credit at HAUM Studios",
        "app": "Momence",
    },
    "ritual": {
        "url": "https://order.ritual.co/join-your-friends?promo=STANFORD66377",
        "offer": "Get $10 towards your first Ritual orders",
        "app": "Ritual",
        "note": ("Referral link. Sign up and then search for {which}. "
                 "$5 is applied on signup and $5 after your first order."),
    },
    "vuori": {
        "url": ("https://vuoriclothing.com/?utm_medium=EMAIL&utm_campaign=referral_program"
                "&utm_source=loyalty&sref_id=1KISMQ4"
                "&cref_id=7d34f858-f559-4074-be75-c6e17634c03f"),
        "offer": "Get 20% off at Vuori",
        "app": "Vuori",
    },
    "wework": {
        "url": "https://refer.wework.com/i/nolastan",
        "offer": "Get a month free on a 12-month WeWork membership",
        "app": "WeWork",
    },
}
DAY_ABBR = ("Mo", "Tu", "We", "Th", "Fr", "Sa", "Su")
DAY_SHORT = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")


def clock(hhmm: str) -> str:
    """"17:30" → "5:30pm"; "12:00" → "12pm"."""
    h, m = int(hhmm[:2]), hhmm[3:5]
    suffix = "am" if h < 12 or h == 24 else "pm"
    h = h % 12 or 12
    return f"{h}{'' if m == '00' else ':' + m}{suffix}"


def day_runs(days: set) -> list:
    """Day indices → runs of consecutive days, reading the week as a circle.

    A week that runs through Sunday into Monday is one run to a reader and two
    to a Monday-first walk, so for those sets the walk starts just after a day
    the set lacks: that is what lets "Su,Mo,Tu,We,Th" read as Sun–Thu rather
    than "Mon–Thu, Sun".

    The rotation is conditional, and the unconditional version looks right
    until you feed it a gap. Every set with a day missing has somewhere to
    rotate to, so an unconditional rotation fires on sets that never touch
    Sunday and starts the label mid-week — "Mo,Tu,Th" printing as
    "Thu, Mon, Tue", which reads as broken data rather than as a closed
    Wednesday (#349). Only a set holding both Sunday and Monday can actually
    wrap, so only that one rotates; every other set is walked from Monday.
    """
    start = (next(i for i in range(7) if i not in days) + 1
             if 6 in days and 0 in days else 0)
    runs, run = [], []
    for k in range(7):
        i = (start + k) % 7
        if i in days:
            run.append(i)
        elif run:
            runs.append(run)
            run = []
    if run:
        runs.append(run)
    return runs


def days_label(days: set) -> str:
    if len(days) == 7:
        return "Daily"
    parts = []
    for run in day_runs(days):
        if len(run) >= 3:
            parts.append(f"{DAY_SHORT[run[0]]}–{DAY_SHORT[run[-1]]}")
        else:
            parts.extend(DAY_SHORT[i] for i in run)
    return ", ".join(parts)


def hours_rows(spec: list) -> list:
    """schema.org `openingHours` strings → (days, hours) rows, closed days last.

    Bites writes "Mo,Tu,We,Th,Fr 10:45-20:15" and, for a split shift,
    "Fr 11:45-14:45,16:45-21:30". A day the listing never names is closed, and
    says so, so the reader is not left to notice which day is missing.

    A span covering the whole day says so in words. Bounce's round-the-clock
    spots are the first listings here that never close, and "12am–12am" reads
    as a mistake rather than as all day.
    """
    rows, seen = [], set()
    for line in spec or []:
        head, _, spans = line.partition(" ")
        days = {DAY_ABBR.index(d) for d in head.split(",") if d in DAY_ABBR}
        times = [s.split("-") for s in spans.split(",") if "-" in s]
        if not days or not times:
            continue
        seen |= days
        rows.append((days, ["Open 24 hours" if (a, b) in (("00:00", "24:00"), ("00:00", "00:00"))
                            else f"{clock(a)}–{clock(b)}" for a, b in times]))
    rows.sort(key=lambda r: min(r[0]))
    out = [(days_label(d), label) for d, label in rows]
    closed = set(range(7)) - seen
    if out and closed:
        out.append((days_label(closed), ["Closed"]))
    return out


def offer_html(sid: str, listed: list, pad: str) -> str:
    """One directory's referral block, at `pad`'s indent.

    Rendered inside the `.occupant` group when the directory lists only that
    one business, and at the foot of the panel when it lists several.
    """
    ref = REFERRALS[sid]
    which = "this restaurant" if len(listed) == 1 else "these restaurants"
    note = ref.get("note", "").format(which=which)
    # An offer claimed with a code inverts the block. It is the code that
    # earns the reader the offer, not the link, so the code takes the
    # accent and the offer is stated inside its box, over it; the merchant's
    # own address drops to an ordinary link beneath, labelled with the host
    # so it says where it goes. The code is plain text in the HTML —
    # <ktp-copy> only adds the click — because the reader who has no JS is
    # the one typing it in.
    code = ref.get("code")
    if code:
        host = urllib.parse.urlsplit(ref["url"]).netloc
        host = host[4:] if host.startswith("www.") else host
        return (f'{pad}<p class="occupant-offer occupant-offer-code">\n'
                f'{pad}  <ktp-copy class="offer-code">'
                f'<span class="offer-code-claim">{esc(ref["offer"])}</span>'
                f'<code>{esc(code)}</code></ktp-copy>\n'
                f'{pad}  <a href="{esca(ref["url"])}" rel="sponsored noopener">'
                f'<span class="ic ic-link"></span>{esc(host)}</a>'
                + (f'\n{pad}  <small>{esc(note)}</small>' if note else "")
                + f'\n{pad}</p>\n')
    return (f'{pad}<p class="occupant-offer">'
            f'<a href="{esca(ref["url"])}" rel="sponsored noopener">'
            f'{esc(ref["offer"])}</a>'
            + (f'\n{pad}<small>{esc(note)}</small>' if note else "")
            + '</p>\n')


def numbers_in_range(rec: dict) -> bool:
    """Whether the heading's range already says every street number the parcel has.

    "609–615 Cortland Avenue" over a row reading "609, 615", or "32–36 Richland
    Avenue" over "32, 34, 36", is the same fact twice: that was 89% of the
    7,372 pages carrying the row. The row stays where the parcel skips numbers
    the range would imply ("747–777 Beach Street": 747, 757, 761, 765, 777), or
    holds one the range can't express, like a lettered unit.
    """
    m = re.match(r"(\d+)[–-](\d+) ", page_title(rec))
    nums = [str(n).strip() for n in rec.get("street_numbers_on_parcel") or []]
    if not m or not all(n.isdigit() for n in nums):
        return False
    nums = sorted(int(n) for n in nums)
    return (nums[0] == int(m[1]) and nums[-1] == int(m[2])
            and (len(nums) <= 2 or all(b - a == 2 for a, b in zip(nums, nums[1:]))))


SURVEY_TYPE_WORD = {**{k: v for k, v in PERMIT_TYPE_WORD.items()}, **STREET_TYPE_WORD,
                    **{v.upper(): v for v in STREET_TYPE_WORD.values()}}
SURVEY_ADDRESS = re.compile(r"^(\d+)[A-Za-z]?(?:\s*[-–]\s*(\d+)[A-Za-z]?)?(?:\s+(.+?))?\.?$")


SPELLED_ORDINAL = {w: ordinal_word for ordinal_word, w in (
    ("1ST", "FIRST"), ("2ND", "SECOND"), ("3RD", "THIRD"), ("4TH", "FOURTH"),
    ("5TH", "FIFTH"), ("6TH", "SIXTH"), ("7TH", "SEVENTH"), ("8TH", "EIGHTH"),
    ("9TH", "NINTH"), ("10TH", "TENTH"), ("11TH", "ELEVENTH"), ("12TH", "TWELFTH"),
    ("13TH", "THIRTEENTH"), ("14TH", "FOURTEENTH"), ("15TH", "FIFTEENTH"),
    ("16TH", "SIXTEENTH"), ("17TH", "SEVENTEENTH"), ("18TH", "EIGHTEENTH"),
    ("19TH", "NINETEENTH"), ("20TH", "TWENTIETH"), ("21ST", "TWENTY-FIRST"),
    ("22ND", "TWENTY-SECOND"), ("23RD", "TWENTY-THIRD"), ("24TH", "TWENTY-FOURTH"),
    ("25TH", "TWENTY-FIFTH"), ("26TH", "TWENTY-SIXTH"))}


def ordinal_of(n: str) -> str:
    """"5" → "5TH", "22" → "22ND": EAS's spelling, for `street_display`."""
    tens = int(n) % 100
    suffix = "TH" if 10 <= tens <= 20 else {1: "ST", 2: "ND", 3: "RD"}.get(int(n) % 10, "TH")
    return n + suffix


def parse_survey_address(text: str) -> list:
    """`(lo, hi, street key, street display)` for each address a survey wrote.

    Surveys spell addresses their own way — "126-130 Laguna St", "615-29 Hayes
    Street", "74 OTIS", "730 Polk Street/771 Ellis Street", "900 and 900–02
    22nd Street" — so each is reduced to a number range and a street that can
    be compared with the page's own. A part with no street ("900 and …") takes
    the street of the part after it; one with no type ("425 Potrero") keys on
    its name alone. Anything that is not a number and a street is dropped.
    """
    # "(form address 724–732 Innes Avenue)" is the survey's aside, and "1/2"
    # is a half-address, not a second one.
    text = re.sub(r"\([^)]*\)", "", text or "")
    text = re.sub(r"(\d)\s+to\s+(\d)", r"\1-\2", text)
    parts = [x.strip() for x in re.split(r"(?<!\d)/|/(?!\d)|;|\band\b|&", text) if x.strip()]
    out, street = [], None
    for part in reversed(parts):
        m = SURVEY_ADDRESS.match(part)
        if not m:
            return []
        lo, hi, rest = m.group(1), m.group(2), m.group(3)
        # "615-29" is the survey's shorthand for 615–629.
        if hi and len(hi) < len(lo):
            hi = lo[:len(lo) - len(hi)] + hi
        # "3157 - 17th Street" spaces the dash it leaves hanging off the number.
        rest = re.sub(r"^[-–]\s*", "", rest or "")
        if "," in rest or re.match(r"\d+/\d+", rest):
            return []
        if rest:
            tokens = rest.rstrip(".").upper().split()
            stype = (SURVEY_TYPE_WORD.get(tokens[-1].rstrip("."))
                     if len(tokens) > 1 else None)
            name = tokens[:-1] if stype else tokens
            # "Geary Blvd. Boulevard" says its type twice.
            if stype and len(name) > 1 and SURVEY_TYPE_WORD.get(name[-1].rstrip(".")) == stype:
                name = name[:-1]
            # "194-198 5 Street" leaves the ordinal's suffix off.
            name = [ordinal_of(t) if t.isdigit() else t for t in name]
            # "Seventeenth Street" and the parcel's "17TH ST" are one street.
            key = " ".join(SPELLED_ORDINAL.get(t, t) for t in name)
            key = " ".join(street_display(key, "").lower().split())
            street = (key, stype, street_display(" ".join(name), stype or ""))
        if not street:
            return []
        out.append((int(lo), int(hi or lo), *street))
    return out[::-1]


def surveyed_addresses(rec: dict) -> list:
    """The addresses a survey filed the building under that the page doesn't
    already list, written the way the page writes its own.

    "Address as surveyed" was a row in each survey's panel, which made which
    address the survey used a fact about the survey. It is a fact about the
    building — one more address it has been known by — so it joins the
    Addresses list, and only where the list doesn't already hold it: "1064
    Stockton Street" on 1060–1064 Stockton Street, or "1200 Larkin Street"
    beside the parcel's own alias, says nothing new.
    """
    known = []
    for addr in [page_title(rec), *(alias_display(x) for x in rec.get("also_addressed") or [])]:
        known += parse_survey_address(addr)
    own = parse_survey_address(page_title(rec))
    nums = {int(n) for n in rec.get("street_numbers_on_parcel") or [] if str(n).strip().isdigit()}
    out = []
    for s in surveys_of(rec):
        for lo, hi, key, stype, display in parse_survey_address(s.get("address_as_surveyed") or ""):
            # Listed already when both ends of the survey's range are numbers
            # the page has on that street. The street is matched by name alone:
            # a survey that wrote "Kearny Avenue" for the parcel's 1031 Kearny
            # Street means the same door.
            def known_at(n):
                return (any(k[2] == key and k[0] <= n <= k[1] for k in known)
                        or (own and own[0][2] == key and n in nums))
            if known_at(lo) and known_at(hi):
                continue
            # A survey that names no street type is on the page's own street
            # when the name matches it, and is written with that street's type.
            if not stype:
                match = next((k for k in known if k[2] == key and k[3]), None)
                if match:
                    display = match[4]
            out.append((lo, hi, key, display))
    # "224-230 and 232-238 Waller St" beside another survey's "224-238": the
    # wider range already says the narrower one.
    out = [a for a in out if not any(
        b != a and b[2] == a[2] and b[0] <= a[0] and a[1] <= b[1] for b in out)]
    return list(dict.fromkeys(
        f"{lo}–{hi} {display}" if hi != lo else f"{lo} {display}"
        for lo, hi, _, display in out))


def addresses_panel_html(rec: dict, indent: str) -> str:
    """Every address the parcel answers to, written out whole, one per line.

    The street numbers the heading's range doesn't already say, and the
    addresses on other streets (`also_addressed`), were two "At a glance" rows
    — "3682, 3684, 3688…" beside "495 Dolores Street, 497 Dolores Street" —
    which left the reader to put the street back on the first. Each line here
    names its street. Where the range does say every number, the heading's
    address opens the list so the others read as the same building's.
    """
    title = page_title(rec)
    street = title.split(" ", 1)[1]
    nums = rec.get("street_numbers_on_parcel") or []
    # Hand-authored pages sometimes hold these as numbers rather than strings.
    lines = ([f"{n} {street}" for n in nums] if nums and not numbers_in_range(rec)
             else [])
    also = [alias_display(x) for x in rec.get("also_addressed") or []]
    surveyed = surveyed_addresses(rec)
    if not lines and not also and not surveyed:
        return ""
    if not lines:
        lines = [title]
    lines = list(dict.fromkeys(lines + also + surveyed))
    items = "".join(f'{indent}    <li>{esc(x)}</li>\n' for x in lines)
    return (f'{indent}<section class="panel panel-addresses">\n'
            f'{indent}  <h3>Addresses</h3>\n'
            f'{indent}  <ul class="address-list">\n{items}{indent}  </ul>\n'
            f'{indent}</section>\n')


def glance_panel_html(rec: dict, indent: str) -> str:
    title = page_title(rec)
    p = rec.get("parcel", {})
    a = rec.get("assessment", {})
    b = rec.get("building") or {}
    rows = []
    # Researched identity: who designed the building, who built it. Single
    # facts, so spec rows — never a paragraph each. The name it goes by is not
    # a row: where a page records one it is the hero's heading.
    # No "Completed" row: a completion year is dated, so it is on the rail,
    # as the "Built" entry or its own (see `completed_item`).
    for icon, key, val in (("ic-home", "Formerly", b.get("former_name")),
                           ("ic-ruler", "Architect",
                            with_note(b.get("architect"), b.get("architect_note"))),
                           # The builder reads on the timeline's "Built"
                           # entry, or on the source's own completion entry
                           # that stood it down by naming them (`built_item`).
                           # The row is the fallback for a page with no build
                           # year, whose rail has neither.
                           ("hgi-labor", "Builder",
                            None if p.get("year_built") and not placeholder_superseded(rec) else
                            with_note(b.get("builder"), b.get("builder_note"))),
                           ("ic-plan", "Developer", b.get("developer")),
                           ("ic-calendar", "First owner", b.get("first_owner")),
                           # The style as some source other than a survey states
                           # it — a newsletter, a context statement's prose. The
                           # survey panel's own "Style" row reads
                           # `historic_survey.style` and is the commoner case;
                           # this is the one for a building no survey reached.
                           ("hgi-court-house", "Style", b.get("style")),
                           # The tract the lot was sold out of. A standing fact
                           # about the ground, which is why it sits here rather
                           # than on the rail: the subdivision has a date, the
                           # building's relationship to it doesn't.
                           ("ic-plan", "Subdivision", b.get("subdivision")),
                           # What the record says occupied the ground before,
                           # where no dated entry carries it. A predecessor with
                           # dates belongs on the timeline instead.
                           ("ic-pin", "Site before", b.get("site_before")),
                           # A house that arrived on a lorry: where it stood
                           # before is identity, not a dated event — the move
                           # itself is already an entry on the rail.
                           ("ic-pin", "Moved from", b.get("relocated_from"))):
        if val:
            rows.append((icon, key, val))
    # The cost the builder gave when the work was permitted. Not the assessed
    # value, and never enters the chart.
    build_cost = b.get("cost_usd")
    if build_cost:
        rows.append(("ic-value", "Cost when built", f"${int(build_cost):,}"))
    # No "Street numbers" or "Also addressed" rows: the addresses panel lists
    # every address the parcel answers to (see `addresses_panel_html`).
    # The number the building was known by before the street around it
    # changed — a renumbering, or a street the city absorbed. Not
    # `also_addressed`, which is an address the parcel still answers to, and
    # not `relocated_from`, which is a building that moved rather than an
    # address that did.
    if b.get("former_address"):
        rows.append(("ic-pin", "Formerly addressed", alias_display(b["former_address"])))
    stair = rec.get("adjoining_public_stair") or {}
    if stair.get("name"):
        # A public stair running up the side of the parcel is the building's
        # own fact, and what it is worth saying is where it goes — which is
        # the street at its far end, not the one this page is already on.
        far = [x for x in (stair.get("connects") or [])
               if x.lower() not in title.lower()]
        rows.append(("ic-pin", "Adjoining stair",
                     ", to ".join([stair["name"], *far[:1]])))
    # No "Construction" or "Residential units" rows: both are hero tags (see
    # `measurement_tags`).
    # No "Assessed fixtures" row: the value figure prints fixtures beside the
    # total they are part of (see `value_figure_html`).
    # Why a parcel pays no tax on the figures the chart above it prints. The
    # roll's exemption column is the assessor's own word for the use the
    # exemption was granted for — "Welfare" for a nonprofit's office building,
    # "Church" for a congregation's — and on six pages it was the one thing in
    # `assessment` no key read. Where the roll also gives the exempted amount it
    # rides in the same row: it is not the chart's total, and on 57 Post Street
    # it is under half of it.
    if a.get("exemption"):
        rows.append(("ic-value", "Tax exemption",
                     with_note(a["exemption"],
                               f"${a['exemption_value']:,} exempt"
                               if a.get("exemption_value") else None)))
    # No "Last sale" row: the date is a hero tag, "Sold March 4, 2019" (see
    # `tags_html`).
    # No historic status row: the hero tag already states it in words, and the
    # row's only addition is the raw CEQA code letter — a citation, which means
    # nothing to a reader on its own. Same reasoning as the district panel's
    # article number. The code stays in data.json; it just isn't printed.
    #
    # Nor a city landmark row: the hero tag carries the number ("City landmark
    # #100", see `landmark_tags`), and the designated name is the heading
    # where the page records no other (see `building_name`).
    if not rec.get("permits"):
        rows.append(("ic-clock", "Permits on file", "None"))
    if not rows:
        return ""
    # One fact is not a list: an "At a glance" eyebrow over a single row reads
    # as a heading and a label stacked over one value. The row's own label,
    # with its icon, becomes the eyebrow, in ink since it is now what the
    # panel is about, and the value prints under it.
    if len(rows) == 1:
        (i, k, v), = rows
        return (f'{indent}<section class="panel panel-fact">\n'
                f'{indent}  <h3>{icon_html(i)}{esc(k)}</h3>\n'
                f'{indent}  <p class="fact-v">{esc(v)}</p>\n'
                f'{indent}</section>\n')
    body = "\n".join(
        f'{indent}    <div class="spec">{icon_html(i)}'
        f'<span class="spec-k">{esc(k)}</span>'
        f'<span class="spec-v">{esc(v)}</span></div>' for i, k, v in rows)
    return (f'{indent}<section class="panel">\n'
            f'{indent}  <h3>At a glance</h3>\n'
            f'{indent}  <dl class="speclist">\n{body}\n{indent}  </dl>\n'
            f'{indent}</section>\n')


# The district panel is the one block whose subject is the district and not the
# building. Its most interesting fact is the plainest — this address stands
# inside a named historic district — and the old layout set that fact in label
# type above four undifferentiated rows. These helpers put the name in the
# headline and reduce the rows to standing: what the district is on, and what
# it is not.

DISTRICT_KIND = re.compile(
    r"\s+(Historic|Conservation|Early Residential|Neighborhood Commercial|"
    r"Industrial|Cultural Landscape)\s+District"
    r"(\s+Extension|\s+Addition|\s+\(Discontiguous\))?$")


def split_district_name(name: str) -> tuple:
    """("Panhandle Historic District") -> ("Panhandle", "Historic district").

    The type moves to the panel's eyebrow so the headline can be the district
    itself. 110 of the 113 district names in the data end in a type phrase;
    the three that don't — "Auxiliary Water Supply System (Discontiguous)" and
    its like — keep their whole name and take the generic eyebrow, which is
    what the fallback is for. Trailing qualifiers ("Extension",
    "(Discontiguous)") ride up with the type rather than dangling off a
    headline that no longer says what they qualify.
    """
    m = DISTRICT_KIND.search(name)
    if not m:
        return name, "Historic district"
    kind = f"{m.group(1)} district{m.group(2) or ''}".strip()
    return name[:m.start()].strip(), kind.capitalize()


def district_eyebrow(d: dict, kind: str) -> str:
    """The panel's eyebrow label.

    A designation outranks the name's own type, because being a city landmark
    district is the strongest thing the panel has to say and it is identity,
    not consequence — so it belongs beside the name rather than in the list
    below. The article number rides in line with the label: it is a citation,
    and it means nothing to a reader on its own.
    """
    a = (d.get("article_10_11_status") or "")
    if a.startswith("Article 10"):
        return "Article 10 city landmark district"
    if a.startswith("Article 11"):
        return "Article 11 conservation district"
    return kind


# listed > eligible > neither. The icon carries the step, never the subject:
# the label already says which register it is, so a glyph per register would
# distinguish rows their own words distinguish.
STANDING_ICON = {"listed": "ic-check", "eligible": "ic-eligible", "none": "ic-none"}
STANDING_RANK = {"listed": 0, "eligible": 1, "none": 2}
STANDING_PHRASE = {"listed": "Listed on the {}",
                   "eligible": "Eligible for the {}",
                   "none": "Not on the {}"}


def standing_tier(status: str) -> str:
    s = (status or "").strip().lower()
    if s == "listed":
        return "listed"
    if s.startswith("eligible"):
        return "eligible"
    return "none"


def standing_rows(d: dict) -> list:
    """(tier, sentence) per line, affirmative first."""
    rows = []
    ca, nr = d.get("california_register_status"), d.get("national_register_status")
    ca_t = standing_tier(ca) if ca else None
    nr_t = standing_tier(nr) if nr else None
    # Two registers at the same standing are one fact, not two rows.
    if ca_t and ca_t == nr_t:
        rows.append((ca_t, STANDING_PHRASE[ca_t].format(
            "California and National Registers")))
    else:
        if ca_t:
            rows.append((ca_t, STANDING_PHRASE[ca_t].format("California Register")))
        if nr_t:
            rows.append((nr_t, STANDING_PHRASE[nr_t].format("National Register")))
    # Local designation appears here only in the negative: when the district
    # carries it, the eyebrow has already said so. "Not a city landmark
    # district" and not "no local landmark protection" — the row is about the
    # district, and a building can be an Article 10 landmark in its own right
    # inside a district that holds nothing (573 Castro Street is exactly that),
    # so an unqualified line would contradict the tag beside it.
    a = d.get("article_10_11_status") or ""
    if a and not a.startswith(("Article 10", "Article 11")):
        rows.append(("none", "Not a city landmark district"))
    rows.sort(key=lambda r: STANDING_RANK[r[0]])
    return rows


LEGACY_REGISTER = {"listed": "Listed", "eligible": "Eligible (not listed)",
                   "no": "Not listed", "not listed": "Not listed"}


def district_record(rec: dict) -> dict:
    """The district in the shape the panel renders, whichever shape it is stored in.

    Pages seeded from DataSF carry `california_register_status` and
    `article_10_11_status`. Sixteen pages written by hand before the seeder
    existed carry `california_register: "Eligible"` and `article_10: "Listed"`
    instead. Normalising here keeps one renderer for both rather than two
    renderers that will drift.

    Returns {} when the record names no district: eight parcels carry a
    `historic_district` block whose only job is to record that a spatial query
    found nothing, and those pages must render no panel at all.
    """
    d = district_of(rec)
    if not d or not d.get("name"):
        return {}
    if d.get("california_register_status") or d.get("national_register_status"):
        return d
    out = dict(d)
    for legacy, key in (("california_register", "california_register_status"),
                        ("national_register", "national_register_status")):
        raw = str(d.get(legacy) or "").strip()
        if raw:
            out[key] = LEGACY_REGISTER.get(raw.lower(), raw)
    if str(d.get("article_10") or "").strip().lower() == "listed":
        out["article_10_11_status"] = "Article 10 historic district"
    elif str(d.get("article_11") or "").strip().lower() == "listed":
        out["article_10_11_status"] = "Article 11 conservation district"
    elif ("article_10" in d or "article_11" in d
          or "article_10_local_landmark_district" in d):
        # Only claim the absence where the record actually speaks to it.
        out["article_10_11_status"] = "No local landmark protection"
    return out


@functools.lru_cache(maxsize=None)
def _district_hubs(city_slug: str) -> frozenset:
    """The district slugs that have a hub page in this city, read off the tree.

    Which districts earned a hub is a fact about the whole city — the
    threshold is `DISTRICT_MIN_PAGES` documented buildings — so it cannot be
    computed from one page's `data.json`. Reading the built directory back is
    how the renderer stays incapable of emitting a link to a district hub that
    was held back, which `validate.check_internal_links` would fail on anyway.
    `seed_pages.py districts` writes these; this only ever reads them.
    """
    d = ROOT / city_slug / DISTRICTS_DIR
    if not d.is_dir():
        return frozenset()
    return frozenset(x.name for x in d.iterdir() if (x / "index.html").is_file())


def district_hub_href(city_slug: str, name: str) -> str | None:
    """The hub for this district, or None where the district has no hub.

    A district under the threshold keeps its panel and simply has nowhere to
    link — the panel states the standing either way, and only the name stops
    being a link.

    Takes the city slug rather than a record so hub pages, which have no
    `data.json` of their own, can resolve the same link an address page does.
    """
    slug = district_slug(name)
    return (f"/{city_slug}/{DISTRICTS_DIR}/{slug}/"
            if slug in _district_hubs(city_slug) else None)


def district_href(rec: dict, name: str) -> str | None:
    """`district_hub_href` for the city this page sits in."""
    return district_hub_href(rec["path"].strip("/").split("/")[0], name)


def district_hub_link(city_slug: str, name: str, text: str) -> str:
    """`text` as a link to the district's hub, or as plain text without one."""
    href = district_hub_href(city_slug, name)
    return f'<a href="{esca(href)}">{esc(text)}</a>' if href else esc(text)


def district_link(rec: dict, name: str, text: str) -> str:
    """`district_hub_link` for the city this page sits in."""
    return district_hub_link(rec["path"].strip("/").split("/")[0], name, text)


def district_panel_html(rec: dict, indent: str) -> str:
    d = district_record(rec)
    if not d:
        return ""
    name, kind = split_district_name(d["name"])
    out = [f'{indent}<section class="panel panel-district">',
           f'{indent}  <p class="district-kind">'
           f'{esc(district_eyebrow(d, kind))}</p>',
           f'{indent}  <h3>{district_link(rec, d["name"], name)}</h3>']
    # The survey records a literal "N/A" for districts it never dated. A
    # dateline reading "Significant N/A" is worse than no dateline.
    pos = (d.get("period_of_significance") or "").strip()
    if pos and pos.upper() != "N/A":
        out.append(f'{indent}  <p class="district-dateline">'
                   f'Significant {esc(pos)}</p>')
    rows = standing_rows(d)
    if rows:
        out.append(f'{indent}  <ul class="standing">')
        for tier, sentence in rows:
            cls = ' class="is-none"' if tier == "none" else ""
            out.append(f'{indent}    <li{cls}><span class="ic '
                       f'{STANDING_ICON[tier]}"></span>{esc(sentence)}</li>')
        out.append(f'{indent}  </ul>')
    # Overlapping districts have no home in the headline — a second district
    # would want a second name at the same size. They trail the panel as a
    # note until the layout has an answer for them.
    for other in overlapping_districts(rec):
        out.append(f'{indent}  <p class="district-also">Also within '
                   f'{district_link(rec, other["name"], other["name"])}</p>')
    out.append(f'{indent}</section>')
    return "\n".join(out) + "\n"


# --------------------------------------------------------------------------
# Nearby
# --------------------------------------------------------------------------
# `render_html` is a pure function of one page's `data.json`, so it cannot know
# what stands next door. `scripts/build_link_index.py` works that out for the
# whole city ahead of time and this reads it back — the same arrangement the
# homepage map has with `shared/addresses.geojson`.
#
# The index carries paths and titles and deliberately no hooks, so a page's
# HTML changes when a page is added or removed nearby and not every time a
# neighbor's prose is edited. See that script's docstring for the rest.
NEARBY_INDEX = ROOT / "shared" / "nearby.json"

# The relationship in the reader's terms. This is the context a hook would have
# supplied, and the reason the index doesn't have to carry one.
NEARBY_LABEL = {"street": "Same street",
                "block": "Same block",
                "corner": "Around the corner"}


@functools.lru_cache(maxsize=1)
def _nearby_index() -> dict:
    """page path -> ((href, title, icon, relationship), ...), read once per
    process. `title` is the neighbor's heading — its name where it has one —
    and `icon` the type glyph a named neighbor's heading shows, else "".

    A missing or unreadable index is not an error: the page renders without a
    Nearby block rather than failing. That is what lets a page seeded before
    `build_link_index.py` next runs still render — it simply has no neighbors
    to show until the index catches up with it.
    """
    try:
        raw = json.loads(NEARBY_INDEX.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    paths, titles = raw["paths"], raw["titles"]
    icons = raw.get("icons") or [""] * len(paths)
    # A neighbor that is wholly a place links to the place, not to its
    # address page's forwarding stub (`forward_html`).
    hrefs = list(paths)
    for j, target in (raw.get("forwards") or {}).items():
        hrefs[int(j)] = target
    return {path: tuple((hrefs[j], titles[j], icons[j], cls) for j, cls in near)
            for path, near in zip(paths, raw["near"]) if near}


HOMEPAGE = ROOT / "index.html"

# The homepage's news grid. Other attributes on the list (the map's strip gives
# it an id) must not hide it: when this stopped matching, every page's "in the
# news" strip disappeared without an error. validate.py fails the build if the
# list is there but no card comes out of it.
HOME_NEWS_GRID = re.compile(
    r'<ul\b[^>]*\bclass="[^"]*\bnews-cards\b[^"]*"[^>]*>(.*?)</ul>', re.S)


def homepage_news_cards(page: str) -> list:
    """The inner HTML of each card in the homepage's news grid, in order."""
    grid = HOME_NEWS_GRID.search(page)
    return re.findall(r"<li>(.*?)</li>", grid[1], re.S) if grid else []


@functools.cache
def _homepage_news() -> dict:
    """page path -> article URL, for every card in the homepage's news grid.

    "Recent" news is whatever the homepage is carrying: the twelve newest
    entries the news module published, one card per building. The grid is hand
    maintained, so it is read here rather than recomputed from the corpus — a
    card added or dropped moves the showcase with it on the next render. A
    missing or unreadable homepage just means no page showcases anything.
    """
    try:
        page = HOMEPAGE.read_text(encoding="utf-8")
    except OSError:
        return {}
    out = {}
    for li in homepage_news_cards(page):
        page = re.search(r'<a href="(/[^"]*)">', li)
        story = re.search(r'<a class="card-outlet" href="([^"]+)"', li)
        if page and story:
            out[page[1]] = html.unescape(story[1])
    return out


def news_now_html(rec: dict) -> str:
    """The story that put this building on the homepage, under the hero.

    A reader who clicks a homepage card arrives looking for that story, and on a
    page with a long rail it is the last entry, a long way down. So while the
    card is up, the entry is shown again at the top. It is a pointer to the
    newest entry on the rail, not a second record: the rail keeps it too, and
    the block goes away when the card comes off the homepage. The same shape as
    the entry itself, headline then outlet, because it is the same entry.
    """
    url = _homepage_news().get(rec["path"])
    entry = next((e for e in history_entries(rec)
                  if url and e.get("url") == url and e.get("headline")), None)
    if not entry:
        return ""
    when = entry.get("date", "")
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", when):
        when = long_date(when)
    # The whole strip is the link, so it cannot be mistaken for anything but a
    # way out to the article; the outlet's name and icon still say where to.
    outlet = (f'\n    <span class="news-now-outlet">{esc(entry["outlet"])}'
              f'<span class="news-now-ext">&nbsp;<span class="ic ic-link" aria-hidden="true"></span></span></span>'
              if entry.get("outlet") else "")
    return (f'  <a class="news-now" href="{esca(url)}">\n'
            + (f'    <span class="news-now-kicker">{esc(when)}</span>\n' if when else "")
            + f'    <span class="news-now-head"><em>{esc(entry["headline"])}</em></span>'
            f'{outlet}\n'
            '  </a>\n')


EVENTS_INDEX = ROOT / "events" / "events.json"
EVENT_PANEL_DAYS = 30
PACIFIC = zoneinfo.ZoneInfo("America/Los_Angeles")


@functools.cache
def _events_index() -> tuple:
    """page path -> the events announced there, read once per process.

    events/events.json is the module's committed data file — what the
    calendars said when fetch.py last ran — and the renderer reads it the way
    it reads shared/nearby.json: a missing or unreadable file means no page
    shows a panel, not a build failure.
    """
    try:
        doc = json.loads(EVENTS_INDEX.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}, "", {}
    names = {}
    try:
        src = json.loads((EVENTS_INDEX.parent / "sources.json")
                         .read_text(encoding="utf-8"))
        names = {s["id"]: s["name"] for s in src.get("sources") or []}
    except (OSError, json.JSONDecodeError):
        pass
    out = {}
    for ev in doc.get("events") or []:
        if ev.get("path"):
            out.setdefault(ev["path"], []).append(ev)
    return out, (doc.get("fetched") or "")[:10], names


def event_day(iso: str, today: date) -> str:
    d = datetime.fromisoformat(iso).date()
    if d == today:
        return "Today"
    if d == today + timedelta(days=1):
        return "Tomorrow"
    return f"{DAY_SHORT[d.weekday()]}, {MONTHS[d.month - 1]} {d.day}"


def event_time(ev: dict) -> str:
    """'10am–1:30pm', collapsing a shared am/pm — the occupant-hours style.
    A listing with a date and no time reads 'All day'."""
    if ev.get("all_day"):
        return "All day"
    a = clock(ev["start"][11:16])
    if not ev.get("end"):
        return a
    b = clock(ev["end"][11:16])
    return f"{a[:-2]}–{b}" if a[-2:] == b[-2:] else f"{a}–{b}"


def events_panel_html(rec: dict, indent: str) -> str:
    """What the calendars have announced at this place or parcel, in the aside.

    The thirty-day window is a render decision, not a fetch one: events.json
    holds whatever the calendars announced, and a page shows the near term of
    it. A recurring run — the daily programming a venue hosts — collapses to
    its next occurrence, the way the venue's own listing reads, because forty
    identical rows would bury every other panel.
    """
    by_path, fetched, names = _events_index()
    today = datetime.now(PACIFIC).date()
    horizon = today + timedelta(days=EVENT_PANEL_DAYS)
    events = [e for e in by_path.get(rec["path"], [])
              if today <= datetime.fromisoformat(e["start"]).date() <= horizon]
    if not events:
        return ""
    groups = {}
    for ev in events:
        key = re.sub(r"[^a-z0-9]+", " ", ev["title"].lower()).strip()
        groups.setdefault(key, []).append(ev)

    items = []
    for run in groups.values():
        ev = run[0]
        title = (f'<a class="event-title" href="{esca(ev["url"])}">'
                 f'{esc(ev["title"])}</a>' if ev.get("url")
                 else esc(ev["title"]))
        meta = f"{event_day(ev['start'], today)} · {event_time(ev)}"
        src = names.get(ev.get("source"), ev.get("source") or "")
        # A venue's own calendar is named for the venue: say it once.
        sub = " · ".join(dict.fromkeys(x for x in (ev.get("venue") or "", src) if x))
        items.append(
            f'{indent}    <li class="event">{title}\n'
            f'{indent}      <span class="event-meta">{esc(meta)}</span>'
            + (f'\n{indent}      <span class="event-sub">{esc(sub)}</span>'
               if sub else "")
            + '</li>')
    read = (f'{indent}  <p class="event-read">Calendars read '
            f'{esc(long_date(fetched))}</p>\n' if fetched else "")
    return (f'{indent}<section class="panel panel-events">\n'
            f'{indent}  <h3>Upcoming events</h3>\n'
            f'{indent}  <ul class="event-list">\n' + "\n".join(items)
            + f'\n{indent}  </ul>\n' + read
            + f'{indent}</section>\n')


def nearby_html(rec: dict, indent: str) -> str:
    """The lateral links: the places a reader standing here could walk to.

    Ordered as the index stores them — up and down the street first, then the
    rest of the block, then around the corner — which is widening circles from
    the doorstep rather than a ranking.

    Note what this markup is not: an `<a>` followed by `<br>` and a
    `span.hook`. That pairing is what `validate.hub_html_items` reads a hub's
    generated list back out of, and `check_hub_sync` then requires the same
    item in the hub's `index.md`. The check skips address directories, so this
    block would be safe either way; staying off the pattern means it cannot
    break that check even if the markup is later reused on a hub.
    """
    entries = _nearby_index().get(rec["path"])
    if not entries:
        return ""
    out = [f'{indent}<section class="nearby">',
           f'{indent}  <div class="section-head"><i class="hgi-stroke hgi-location-04"></i>'
           f'<h2>Nearby</h2></div>',
           f'{indent}  <ul class="place-list">']
    for href, title, icon, cls in entries:
        # The index's title is already the name where there is one; a glyph
        # is what marks it as one.
        out.append(f'{indent}    <li><a href="{esca(href)}">'
                   f'{named_link_text(title if icon else None, icon, title)}</a>\n'
                   f'{indent}      <span class="pill pill-muted">'
                   f'{esc(NEARBY_LABEL.get(cls, cls))}</span></li>')
    out += [f'{indent}  </ul>', f'{indent}</section>']
    return "\n".join(out) + "\n"


SOURCE_FOOTER_NAME = {
    "sf-assessor-roll": lambda n: n.replace(" (", ", ").replace(")", ""),
}


def sources_html(rec: dict) -> str:
    """The footer's source list.

    A source need not have a URL. Two pages cite a printed journal article read
    off paper, and a citation with nowhere to link is still a citation — it just
    prints without the link rather than crashing the render.

    `cites` names the passage or item within a source that the page rests on —
    which photograph in a newsletter, which entry in a directory. Forty-two
    sources across thirty-four pages carry one, and without it their footer
    line cites a whole newsletter for a fact found in one paragraph of it.

    `supports` is the other half of that: not where in the source the fact is,
    but which of the page's claims rests on it. A tourist guide listing where
    musicians once lived backs one sentence of a page built otherwise from city
    records, and saying so is the difference between citing it for that claim
    and appearing to cite it for the parcel. It leads the line, where a reader
    scanning the list sees it before deciding how much weight the source
    carries.
    """
    items = []
    for s in rec.get("sources", []):
        name = SOURCE_FOOTER_NAME.get(s["id"], lambda n: n)(s["name"]).replace(" — ", ", ")
        if s.get("cites"):
            name = f'{name}, citing {s["cites"]}'
        if s.get("supports"):
            name = f'{s["supports"]} — {name}'
        retrieved = s.get("retrieved")
        if s.get("query") and retrieved:
            tail = (f'\n        <a href="{esca(s["query"])}">'
                    f'retrieved {retrieved}</a>')
        elif retrieved:
            tail = f'\n        <span>read {retrieved}</span>'
        else:
            tail = ""
        items.append(f'      <li>{esc(name)}{" —" if tail else ""}{tail}</li>')
    return "\n".join(items)


# --------------------------------------------------------------------------
# Structured data
# --------------------------------------------------------------------------
# The site's whole shape is a containment hierarchy — city, neighborhood,
# street, building — and until these blocks landed none of it was declared. A
# `BreadcrumbList` is what puts the trail, rather than a bare URL, under a
# result for a page four levels deep, and it states the same values the
# breadcrumb `<nav>` already renders, in the form a crawler reads.
#
# `validate.check_html` permits any number of `application/ld+json` tags and
# rejects only other scripts, so a page may carry several of these.
def ld_block(obj, indent: str = "  ") -> str:
    """One `<script type="application/ld+json">`, indented into the page."""
    return (f'{indent}<script type="application/ld+json">\n'
            + indent_block(json.dumps(obj, indent=2, ensure_ascii=False), indent)
            + f'\n{indent}</script>')


def data_link(path: str, filename: str) -> str:
    """The `<link rel="alternate">` that points from a page to its own source.

    Every page's `data.json` (or a place's `place.json`, a unit's `unit.json`)
    is published beside it. Naming it in the head lets an assistant or crawler
    that lands on the page read the facts as structured data instead of
    scraping the markup. It is the same file the page is rendered from, so it
    states nothing the page does not.
    """
    return (f'  <link rel="alternate" type="application/json" '
            f'href="{path}{filename}">')


def breadcrumb_ld(crumbs: list) -> dict:
    """`[(name, href or None), ...]` from the top down, current page last.

    The current page carries no `item`: it is where the reader already is, and
    schema.org treats the final crumb's URL as optional for exactly that
    reason. Every crumb above it is absolute, because the consumer is a
    crawler that may have the page out of its directory context.
    """
    items = []
    for i, (name, href) in enumerate(crumbs):
        item = {"@type": "ListItem", "position": i + 1, "name": name}
        if href:
            item["item"] = f"{SITE}{href}"
        items.append(item)
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": items}


def collection_ld(path: str, name: str, desc: str, items: list) -> dict:
    """A hub, as the collection it is: `CollectionPage` wrapping an `ItemList`.

    `items` is `[(name, href), ...]` in the order the page lists them, and the
    positions are that order — a hub's list is sorted (by number up a street,
    by street across a neighborhood), so the sequence is information rather
    than an accident of the walk. Only URLs go in the list: the hook beside
    each entry is this page's own summary of another page, and repeating it
    here would be the same sentence in a second place.
    """
    return {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "url": f"{SITE}{path}",
        "name": name,
        "description": desc,
        "mainEntity": {
            "@type": "ItemList",
            "numberOfItems": len(items),
            "itemListOrder": "https://schema.org/ItemListOrderAscending",
            "itemListElement": [
                {"@type": "ListItem", "position": i + 1, "name": label,
                 "url": f"{SITE}{href}"}
                for i, (label, href) in enumerate(items)],
        },
    }


# Search engines cut a result's title at about 70 characters, and Bing's site
# scan flags every page over it. The site's name is the first thing to give
# up: the search result shows the domain anyway.
TITLE_MAX = 70
TITLE_SUFFIX = " — Know This Place"


def head_title(*options: str) -> str:
    """The `<title>` text: the first option that fits TITLE_MAX, with the site
    name after it where that fits too, else the last option bare. `options`
    run from fullest to shortest, each a complete title, so the site name is
    always the first thing to go."""
    options = [o for o in options if o]
    for o in options:
        if len(o + TITLE_SUFFIX) <= TITLE_MAX:
            return o + TITLE_SUFFIX
        if len(o) <= TITLE_MAX:
            return o
    return options[-1]


FORWARD_MARK = '<meta name="robots" content="noindex">'


def forward_html(rec: dict, target: str, name: str) -> str:
    """The address page of a parcel that is wholly one place (`parcel_place`):
    a stub that sends the reader on to the place's page, which carries the
    parcel's record too. Rendered from data.json like any address page, so
    render parity still holds, and kept out of the sitemap and the map."""
    url = esca(target)
    return (f"<!doctype html>\n<html lang=\"en\">\n<head>\n"
            f"  <meta charset=\"utf-8\">\n"
            f"  <title>{esc(head_title(name))}</title>\n"
            f"  <meta name=\"description\" content=\"{esca(page_title(rec))} is "
            f"{esca(name)}, San Francisco.\">\n"
            f"  <link rel=\"canonical\" href=\"{SITE}{url}\">\n"
            f"  {FORWARD_MARK}\n"
            f"  <meta http-equiv=\"refresh\" content=\"0; url={url}\">\n"
            f"</head>\n<body>\n"
            f"  <h1>{esc(name)}</h1>\n"
            f"  <p>{esc(page_title(rec))} is <a href=\"{url}\">{esc(name)}</a>.</p>\n"
            f"</body>\n</html>\n")


def forwards(rec: dict) -> bool:
    """Whether this address page forwards to a place page (`forward_html`)."""
    return parcel_place(rec) is not None


def render_html(rec: dict) -> str:
    own = parcel_place(rec)
    if own:
        return forward_html(rec, own[0], own[1])
    # A condominium building is the sum of its units' parcels; the view adds
    # the totals and the timeline it reads off them (see `condo_view`).
    if rec.get("condominium"):
        rec = condo_view(rec)
    title = page_title(rec)
    name = building_name(rec)
    heading = name or title
    desc = meta_description(rec)
    lat, lng = rec["coordinates"]["lat"], rec["coordinates"]["lng"]
    zip_code = rec["address"].rsplit(" ", 1)[-1]
    parts = rec["path"].strip("/").split("/")
    city_slug, area_slug, street_slug_, number = parts
    city_name = " ".join(w.capitalize() for w in city_slug.split("-"))
    area_name = " ".join(w.capitalize() for w in area_slug.split("-"))
    # The street name comes off the address itself, so rendering never has to
    # reverse-engineer a slug.
    street_name = title.split(" ", 1)[1]
    # The line under the heading is the building's other identity: a named
    # building shows its street address there ("Castro Theater" over "429–431
    # Castro Street"), a page headed by its address shows what the building is.
    # A second clause says where the building is: the smaller or better-known
    # place the neighborhood is filed under or goes by where there is one —
    # `sub_area` for one page ("Telegraph Hill"), `AREA_SUB` for a whole
    # directory ("Eureka Valley" across the Castro) — and the neighborhood
    # otherwise ("198-unit building · South Beach"). The breadcrumb sits on the
    # map, out of the line of reading, so the hero says it too. Each stored
    # value is the alternative designation alone, so "Union Square,
    # Tenderloin" is stored as "Union Square".
    sub_text = hero_lines(rec)[1]
    # One business on a page for one address heads the page itself, the way a
    # named building does, and the address moves to the line under it.
    biz_heading = business_mode(rec) == "heading"
    if biz_heading:
        lone = trading_rows(rec)[0]
        heading = lone["name"]
        sub_text = title
    sub_alt = (rec.get("sub_area") or AREA_SUB.get((city_slug, area_slug))
               or area_display(f"{city_slug}/{area_slug}"))
    sub_text += f" · {sub_alt}"
    # `address_range` comes in two shapes — the "100–102" string `build_record`
    # writes, and the {low, high, …} object a hand-edited page may carry. The
    # crumb and the JSON-LD both read it, so both go through `range_label`;
    # without it a dict's Python repr lands in the breadcrumb and the
    # BreadcrumbList name.
    crumb_number = range_label(rec.get("address_range")) or number
    street_addr_plain = title.replace("–", "-")
    # A reader arriving from a business's map listing searched for the
    # business, so the tab names it first ("C-H Cleaners, 4548–4554 18th
    # Street").
    # Up to two names — a shared kitchen trading as three brands would bury
    # the address — and never one the heading already says (Hotel Triton).
    trading = [r["name"] for r in trading_rows(rec)
               if name_key(r["name"]) not in name_key(building_name(rec) or title)]
    tab_title = ", ".join((trading if len(trading) <= 2 else trading[:2])
                          + [building_name(rec) or title])
    # The `<title>` is what a search result shows and what a search matches
    # first, and people search a building by its street address and city
    # ("1010 14th Street San Francisco"). So it always carries both: a named
    # building keeps its name first and adds the address after it.
    search_title = ", ".join([tab_title] + ([title] if building_name(rec) else [])
                             + [city_name])
    # Too long for a search result, the trading names go first, then the
    # city; the building's own name and its address always stay (`head_title`).
    bare = [building_name(rec) or title] + ([title] if building_name(rec) else [])
    head = head_title(search_title, ", ".join(bare + [city_name]), ", ".join(bare))

    # Panels belong beside the main column whenever there is a main column for
    # them to sit beside — the empty column a split risks is the left one, and a
    # page with any timeline entry, art or prose at all has something to put
    # there. Only a page that is nothing but panels stacks them full width.
    has_panels = bool(occupants_panel_html(rec, "") or place_panel_html(rec, "")
                      or addresses_panel_html(rec, "")
                      or glance_panel_html(rec, "")
                      or district_panel_html(rec, "") or open_space_panel_html(rec, "")
                      or survey_panel_html(rec, "") or residents_panel_html(rec, "")
                      or events_panel_html(rec, ""))
    # A rail holding nothing but the building's own year is not a column: it
    # would put one dot beside a full stack of panels. Those pages keep
    # stacking full width, as they did when the year was a tag in the hero.
    has_main = bool(public_art_html(rec, "") or narrative_html(rec, "")[1]
                    or timeline_html(rec, "").count('<li class="vtl-item"') > 1)
    use_cols = has_panels and has_main
    ind = "      " if use_cols else "  "
    # A lone business heads the page, under the heading
    # (`business_card_html`); several head the aside, then what is happening
    # there next.
    panels = (occupants_panel_html(rec, ind) + events_panel_html(rec, ind)
              + place_panel_html(rec, ind)
              + open_space_panel_html(rec, ind)
              + addresses_panel_html(rec, ind)
              + glance_panel_html(rec, ind) + residents_panel_html(rec, ind)
              + survey_panel_html(rec, ind) + district_panel_html(rec, ind))
    art = public_art_html(rec, ind)
    timeline = timeline_html(rec, ind)
    lead_html, sections = narrative_html(rec, ind)
    main_col = "\n".join(x for x in (art, timeline, sections) if x)

    if use_cols:
        body = ('  <div class="cols">\n    <div class="main">\n'
                + main_col
                + '    </div>\n\n    <aside class="aside">\n'
                + panels
                + '    </aside>\n  </div>\n')
    else:
        body = main_col + ("\n" if main_col and panels else "") + panels

    ld = {
        "@context": "https://schema.org",
        "@type": "Place",
        "name": heading,
        "url": f"{SITE}{rec['path']}",
        "address": {"@type": "PostalAddress", "streetAddress": street_addr_plain,
                    "addressLocality": city_name, "addressRegion": "CA",
                    "postalCode": zip_code, "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": lat, "longitude": lng},
        "containedInPlace": {"@type": "Place", "name": area_name,
                             "url": f"{SITE}/{city_slug}/{area_slug}/"},
        "description": desc,
    }
    # A city landmark is the one designation schema.org has a type for.
    if rec.get("city_landmark"):
        ld["@type"] = "LandmarksOrHistoricalBuildings"
    crumbs_ld = breadcrumb_ld([
        (city_name, f"/{city_slug}/"),
        (area_name, f"/{city_slug}/{area_slug}/"),
        (street_name, f"/{city_slug}/{area_slug}/{street_slug_}/"),
        (crumb_number, None),
    ])
    # The parcel's identifiers ride the map chip's second line, so they render
    # nowhere else — not the district tag, the glance panel's Parcel row, or
    # the .sub's ZIP. The trail above it names ancestors only; the leaf is the
    # page itself (the BreadcrumbList still carries it for search).
    sup = rec.get("parcel", {}).get("supervisor_district")
    crumb_meta = " · ".join(x for x in (
        f"District {sup}" if sup else "",
        (f"Block {rec['block']}, Lot {rec['lot']}"
            if rec.get("block") and rec.get("lot") else ""),
        f"ZIP {zip_code}") if x)

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(head)}</title>
  <meta name="description" content="{esca(desc)}">
  <link rel="canonical" href="{SITE}{rec['path']}">
{data_link(rec['path'], 'data.json')}
{ICON_LINKS}
{CSS_LINK}
{HUGEICONS_LINK}
  <script type="module" src="/shared/site.js"></script>
{ld_block(ld)}
{ld_block(crumbs_ld)}
</head>
<body>
<div class="map-shell">
  <ktp-map location="{lat},{lng}" label="{esca(heading)}">
    <figure class="media media-map">
      <div class="media-empty" data-nosnippet>
        <span class="ic ic-pin"></span>
        <span>{lat:.4f}, {'−' if lng < 0 else ''}{abs(lng):.4f}</span>
        <small>The map of the surrounding blocks draws here with JavaScript on.</small>
      </div>
    </figure>
  </ktp-map>
  <a class="map-brand" href="/">Know This Place</a>
  <div class="map-id">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="/{city_slug}/">{esc(city_name)}</a>{CRUMB_SEP}
      <a href="/{city_slug}/{area_slug}/">{esc(area_name)}</a>{CRUMB_SEP}
      <a href="/{city_slug}/{area_slug}/{street_slug_}/">{esc(street_name)}</a>
    </nav>
    <p class="crumb-meta">{esc(crumb_meta)}</p>
  </div>
</div>

<main>
  <section class="hero">
    <div>
      {business_heading_html(lone) if biz_heading else heading_html(rec, heading)}
      <p class="sub">{esc(sub_text)}</p>
{business_card_html(rec, "      ")}      <ul class="tags">
{tags_html(rec)}
      </ul>
{value_figure_html(rec, "      ")}    </div>
{facade_media(rec, heading, "media media-lift", "    ", note=STREETVIEW_NOTE, carousel=True)}
  </section>

{news_now_html(rec)}{lead_html}
{body}
{condo_units_html(rec, "  ")}{nearby_html(rec, "  ")}</main>

<footer class="site-footer">
  <section class="sources">
    <h2>Sources</h2>
    <ul>
{sources_html(rec)}
    </ul>
  </section>
  <p class="feedback-cta">
    <a href="{feedback_url(heading, rec['path'])}">Request an edit</a>
  </p>
  <p class="colophon">Know This Place is an
  <a href="{REPO}">open source</a> project by <a href="https://stanfordrosenthal.com">Stanford Rosenthal</a>.</p>
  <p class="land-ack">Created with care in Yelamu, also known as San Francisco, on the unceded, traditional Tribal lands of the Ramaytush &amp; Muwekma Ohlone people.</p>
</footer>
</body>
</html>
"""


# --------------------------------------------------------------------------
# Places — the fifth page type
# --------------------------------------------------------------------------
# A park, a plaza, or a named place inside a park: Mission Dolores Park, the
# Rose Garden. None of them is a building, and most have no street number, so
# none of them fits `/<area>/<street>/<number>/`. They sit one level up, at
# `/<city>/<area>/<place-slug>/`, beside the street directories of the
# neighborhood they are in, and their source is `place.json` rather than
# `data.json` — a different file, so that every tool walking the tree for
# address pages (`rglob("data.json")`) goes on seeing address pages only.
#
# Everything a place page states comes from the Recreation and Park
# Department's two inventories (DATA-SOURCES.md → sf-rpd-properties,
# sf-rpd-facilities), plus the parcels it sits on and, for a place the city's
# address register gives a number, that address. What the page says about the
# parcel is the parcel page's to say: the place page links to it — except
# where the parcel is wholly the place, and the place page says it instead
# (`parcel_place`, `forwarding_parcel`).
PLACE_FILE = "place.json"

# The closed vocabulary, as `ADDRESS_TOP_LEVEL_KEYS` is for an address page.
PLACE_KEYS = frozenset({
    "name", "path", "kind", "type", "coordinates", "acres", "address",
    "street_addresses", "managed_by", "complex", "rpd_name", "rpd_property_id",
    "rpd_object_ids", "part_of", "parcels", "facilities", "hook",
    "historical_record", "building", "narrative", "unknowns", "sources",
    "photo",
})

# The Rec & Park facility types that are the park's own upkeep rather than
# anything a visitor goes to — a lawn polygon, a shed, a service road. They
# stay off the page's list of what is in the park.
FACILITY_TYPES_NOT_LISTED = frozenset({
    "Hardscaped Area", "Landscaped Area", "Non-landscaped Greenspace",
    "Cargo Container", "Maintenance Building", "Maintenance Facility", "Road",
    "Aggregate", "Office Trailer", "Parking Lot", "Multi-use Paved",
    "Natural Resource Management Area",
})

# Rec & Park files a property with no address of its own under its
# headquarters, McLaren Lodge at 501 Stanyan Street — every section of Golden
# Gate Park and the whole of Sunset Dunes carry it. It is not the place's
# address, and the page does not print it as one.
RPD_HQ_ADDRESS = "501 Stanyan St"


def is_place_dir(d: Path) -> bool:
    return (d / PLACE_FILE).is_file()


@functools.lru_cache(maxsize=1)
def place_index() -> tuple:
    """Every place on the site: ((path, name, type, parcels), ...), by path.

    Read off the tree at render time, like `_district_hubs`: a place links to
    the parcel pages beneath it and an address page to the places on its
    parcel, and neither is worth a committed index of its own at this size.
    """
    out = []
    for f in sorted(ROOT.glob(f"*/*/*/{PLACE_FILE}")):
        try:
            rec = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        out.append((rec.get("path") or "", rec.get("name") or "",
                    rec.get("type") or "", tuple(rec.get("parcels") or ())))
    return tuple(out)


@functools.lru_cache(maxsize=1)
def pages_by_apn() -> dict:
    """APN -> address page path, for a place's links to the parcels it covers."""
    return existing_pages_by_apn()


def places_on_parcel(apn: str) -> list:
    """(path, name, type) for every place standing on this parcel."""
    apn = (apn or "").replace("-", "")
    return [(path, name, ptype) for path, name, ptype, parcels in place_index()
            if apn and apn in parcels]


def parcel_place(rec: dict) -> tuple | None:
    """(path, name, type) of the one place a parcel *is*, else None.

    A parcel the roll classes as a vacant lot, carrying exactly one place that
    covers no other parcel, is that park or plaza and nothing else: 2501–2599
    Jackson Street is Alta Plaza Park. Its address page is headed by the place
    and typed as it (`building_name`, `page_type`), instead of reading as an
    empty lot with the park in a panel. A parcel with a building on it — a
    library, a clubhouse — or shared with other places keeps its own identity
    and the "Public space on this parcel" panel.
    """
    if "vacant lot" not in (rec.get("parcel", {}).get("property_class") or "").lower():
        return None
    apn = (rec.get("apn") or "").replace("-", "")
    hits = [(path, name, ptype, parcels) for path, name, ptype, parcels
            in place_index() if apn and apn in parcels]
    if len(hits) != 1 or len(hits[0][3]) != 1 or not hits[0][1]:
        return None
    return hits[0][:3]


def place_panel_html(rec: dict, indent: str) -> str:
    """On an address page: the parks and public spaces on this parcel.

    One row per place, linked. The parcel page is the assessor's and the
    permit office's record of the land; the place page is the park. A reader
    who arrives at 333 Post Street looking for Union Square needs the door.
    """
    places = places_on_parcel(rec.get("apn"))
    if not places:
        return ""
    rows = "\n".join(
        f'{indent}    <div class="spec"><span class="ic ic-pin"></span>'
        f'<span class="spec-k"><a href="{esca(path)}">{esc(name)}</a></span>'
        f'<span class="spec-v">{esc(place_type_label({"type": ptype}))}</span></div>'
        for path, name, ptype in places)
    heading = "Public space on this parcel" if len(places) == 1 \
        else "Public spaces on this parcel"
    return (f'{indent}<section class="panel">\n'
            f'{indent}  <h3>{heading}</h3>\n'
            f'{indent}  <dl class="speclist">\n{rows}\n{indent}  </dl>\n'
            f'{indent}</section>\n')


def acreage(acres) -> tuple:
    """(value html, label) for a stat tile: acres from one up, square feet below."""
    a = float(acres)
    if a >= 1:
        return f"{a:,.1f}<small> acres</small>", "Area"
    return f"{round(a * 43560):,}<small> sq ft</small>", "Area"


# Rec & Park's type codes, for the two that read as a database column rather
# than as words. Every other type is its own plain label, sentence-cased. The
# record panel prints the code as the inventory has it.
PLACE_TYPE_LABEL = {
    "Structure, Historic: Bldg-Other": "Historic structure",
    "Monument, Historic: Sculpture-Art": "Monument",
    "Zoological Garden": "Zoo",
}


def place_type_label(rec: dict) -> str:
    t = rec.get("type") or "Public space"
    t = PLACE_TYPE_LABEL.get(t, t).replace("/", " and ")
    return t[0].upper() + t[1:].lower()


def place_sub(rec: dict) -> str:
    """A place page's `.sub`: what kind of place, and the park it sits in."""
    part_of = rec.get("part_of") or {}
    sub = place_type_label(rec)
    return f"{sub} · {part_of['name']}" if part_of else sub


def place_hook(rec: dict) -> str:
    """A place's line on its neighborhood hub — which is also, for a place
    inside a park, the park's own page, so the park is not named again."""
    if rec.get("hook"):
        return rec["hook"]
    head = place_type_label(rec)
    if rec.get("acres"):
        a = float(rec["acres"])
        head += (f", {a:,.1f} acres" if a >= 1 else f", {round(a * 43560):,} sq ft")
    return head + "."


def place_record_panel_html(rec: dict, indent: str) -> str:
    rows = []
    for icon, key, val in (
            ("ic-home", "Type", rec.get("type")),
            ("ic-pin", "Address", rec.get("address")),
            ("ic-pin", "Street address" if len(rec.get("street_addresses") or []) < 2
             else "Street addresses", "; ".join(rec.get("street_addresses") or [])),
            ("ic-plan", "Managed by", rec.get("managed_by")),
            ("ic-link", "Complex", rec.get("complex")),
            ("ic-help", "Rec & Park name", rec.get("rpd_name")),
            ("ic-ruler", "Architect", (rec.get("building") or {}).get("architect"))):
        if val:
            rows.append((icon, key, val))
    if not rows:
        return ""
    body = "\n".join(
        f'{indent}    <div class="spec">{icon_html(i)}'
        f'<span class="spec-k">{esc(k)}</span>'
        f'<span class="spec-v">{esc(v)}</span></div>' for i, k, v in rows)
    return (f'{indent}<section class="panel">\n'
            f'{indent}  <h3>Recreation and Park record</h3>\n'
            f'{indent}  <dl class="speclist">\n{body}\n{indent}  </dl>\n'
            f'{indent}</section>\n')


def place_parcels_panel_html(rec: dict, indent: str) -> str:
    """The parcels the place covers, each linked where it has a page, and the
    other places that share one of them."""
    apns = rec.get("parcels") or []
    if not apns:
        return ""
    paged = pages_by_apn()
    rows = []
    for apn in apns:
        label = f"Block {apn[:4]}, Lot {apn[4:]}"
        path = paged.get(apn)
        if path and forwarding_parcel(rec):
            path = None  # its address page forwards here
        val = (f'<a href="{esca(path)}">{esc(label)}</a>' if path else esc(label))
        rows.append(f'{indent}    <div class="spec"><span class="ic ic-lot"></span>'
                    f'<span class="spec-k">Assessor\'s block and lot</span>'
                    f'<span class="spec-v">{val}</span></div>')
    shared = sorted({(p, n) for apn in apns for p, n, _t in places_on_parcel(apn)
                     if p != rec["path"]}, key=lambda x: x[1])
    for path, name in shared:
        rows.append(f'{indent}    <div class="spec"><span class="ic ic-pin"></span>'
                    f'<span class="spec-k">Shares a parcel with</span>'
                    f'<span class="spec-v"><a href="{esca(path)}">{esc(name)}</a>'
                    f'</span></div>')
    heading = "Parcel" if len(apns) == 1 else f"Parcels ({len(apns)})"
    return (f'{indent}<section class="panel">\n'
            f'{indent}  <h3>{heading}</h3>\n'
            f'{indent}  <dl class="speclist">\n' + "\n".join(rows) + "\n"
            f'{indent}  </dl>\n'
            f'{indent}</section>\n')


def place_facilities_html(rec: dict, indent: str) -> str:
    """What Rec & Park's facility inventory records inside the place."""
    items = rec.get("facilities") or []
    if not items:
        return ""
    rows = []
    for f in items:
        label = f["name"]
        if f.get("count", 1) > 1:
            label += f" ×{f['count']}"
        name = (f'<a href="{esca(f["path"])}">{esc(label)}</a>' if f.get("path")
                else esc(label))
        # The inventory often names a thing by its type ("Tennis Courts",
        # "Tennis Court"); the type column then says nothing the name hasn't.
        ftype = f.get("type") or ""
        if ftype.lower().rstrip("s") == f["name"].lower().rstrip("s"):
            ftype = ""
        rows.append(f'{indent}    <div class="spec"><span class="ic ic-pin"></span>'
                    f'<span class="spec-k">{name}</span>'
                    f'<span class="spec-v">{esc(ftype)}</span></div>')
    return (f'{indent}<section class="panel">\n'
            f'{indent}  <h3>Facilities</h3>\n'
            f'{indent}  <dl class="speclist">\n' + "\n".join(rows) + "\n"
            f'{indent}  </dl>\n'
            f'{indent}</section>\n')


def forwarding_parcel(rec: dict) -> dict | None:
    """The data.json of the one parcel whose address page forwards to this
    place (`parcel_place`), else None. Its record — permits, the dated
    history, the survey and district findings, zoning — renders here, since
    the parcel no longer has a page of its own."""
    apns = rec.get("parcels") or []
    if len(apns) != 1:
        return None
    path = pages_by_apn().get(apns[0])
    if not path:
        return None
    f = ROOT / path.strip("/") / "data.json"
    try:
        parcel = json.loads(f.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    own = parcel_place(parcel)
    return parcel if own and own[0] == rec.get("path") else None


def merged_sources(*recs) -> list:
    """Every source the records cite, once each, in order."""
    out, seen = [], set()
    for r in recs:
        for src in r.get("sources") or []:
            key = (src.get("id"), src.get("query"))
            if key not in seen:
                seen.add(key)
                out.append(src)
    return out


def render_place_html(rec: dict) -> str:
    parcel = forwarding_parcel(rec)
    if parcel:
        # The park's page is the parcel's page too: its dated history joins
        # the park's, and what the assessor, Planning and DBI say about the
        # land renders here as it would have on the address page.
        parcel = dict(parcel, historical_record=(
            (parcel.get("historical_record") or [])
            + (rec.get("historical_record") or [])))
        if not rec.get("photo") and page_photo(parcel):
            # The file stays beside the address page it was committed to;
            # the park's page reaches it relatively.
            photo = parcel["photo"]
            rel = os.path.relpath(parcel["path"].strip("/") + "/" + photo["file"],
                                  rec["path"].strip("/"))
            rec = dict(rec, photo=dict(photo, file=rel))
        rec = dict(rec, sources=merged_sources(rec, parcel))
    name = rec["name"]
    lat, lng = rec["coordinates"]["lat"], rec["coordinates"]["lng"]
    city_slug, area_slug, _slug = rec["path"].strip("/").split("/")
    city_name = " ".join(w.capitalize() for w in city_slug.split("-"))
    area_name = area_display(f"/{city_slug}/{area_slug}/")
    part_of = rec.get("part_of") or {}
    sub_text = place_sub(rec)
    desc = f"{name}, San Francisco: {place_hook(rec).rstrip('.')} — from the " \
           f"Recreation and Park Department's inventory, fully cited."

    tiles = []
    if rec.get("acres"):
        v, label = acreage(rec["acres"])
        tiles.append(("ic-lot", v, label))
    listed = [f for f in rec.get("facilities") or []]
    if listed:
        tiles.append(("ic-home", f"{sum(f.get('count', 1) for f in listed):,}",
                      "Facilities listed"))
    stats = ""
    if tiles:
        stats = ('  <div class="stats">\n' + "\n".join(
            f'    <div class="stat">{icon_html(i)}'
            f'<span class="stat-val">{v}</span>'
            f'<span class="stat-label">{esc(l)}</span></div>' for i, v, l in tiles)
            + '\n  </div>\n')

    if parcel:
        timeline = timeline_html(parcel, "      ")
        lead_html, sections = narrative_html(
            rec if rec.get("narrative") else parcel, "      ")
        art = public_art_html(parcel, "      ")
    else:
        timeline = timeline_html(rec, "      ") if rec.get("historical_record") else ""
        lead_html, sections = narrative_html(rec, "      ")
        art = ""
    main_col = "\n".join(x for x in (art, timeline, sections) if x)
    panels_ind = "      " if main_col else "  "
    # A park's calendar is most of what a visitor opens its page for, so the
    # announced events head the aside, as they do on an address page.
    panels = (events_panel_html(rec, panels_ind)
              + place_record_panel_html(rec, panels_ind)
              + place_facilities_html(rec, panels_ind))
    if parcel:
        panels += (open_space_panel_html(parcel, panels_ind)
                   + addresses_panel_html(parcel, panels_ind)
                   + glance_panel_html(parcel, panels_ind)
                   + survey_panel_html(parcel, panels_ind)
                   + district_panel_html(parcel, panels_ind))
    panels += place_parcels_panel_html(rec, panels_ind)
    tags = (f'      <ul class="tags">\n{tags_html(parcel)}\n      </ul>\n'
            if parcel and tags_html(parcel).strip() else "")
    if main_col:
        body = ('  <div class="cols">\n    <div class="main">\n' + main_col
                + '    </div>\n\n    <aside class="aside">\n' + panels
                + '    </aside>\n  </div>\n')
    else:
        body = panels

    ld = {
        "@context": "https://schema.org",
        "@type": "Place",
        "name": name,
        "url": f"{SITE}{rec['path']}",
        "geo": {"@type": "GeoCoordinates", "latitude": lat, "longitude": lng},
        "description": desc,
    }
    if part_of:
        ld["containedInPlace"] = {"@type": "Place", "name": part_of["name"],
                                  "url": f"{SITE}{part_of['path']}"}
    crumbs_ld = breadcrumb_ld([
        (city_name, f"/{city_slug}/"),
        (area_name, f"/{city_slug}/{area_slug}/"),
        (name, None),
    ])

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(head_title(f"{name}, {city_name}"))}</title>
  <meta name="description" content="{esca(desc)}">
  <link rel="canonical" href="{SITE}{rec['path']}">
{data_link(rec['path'], 'place.json')}
{ICON_LINKS}
{CSS_LINK}
{HUGEICONS_LINK}
  <script type="module" src="/shared/site.js"></script>
{ld_block(ld)}
{ld_block(crumbs_ld)}
</head>
<body>
<div class="map-shell">
  <ktp-map location="{lat},{lng}" label="{esca(name)}">
    <figure class="media media-map">
      <div class="media-empty" data-nosnippet>
        <span class="ic ic-pin"></span>
        <span>{lat:.4f}, {'−' if lng < 0 else ''}{abs(lng):.4f}</span>
        <small>The map of the surrounding blocks draws here with JavaScript on.</small>
      </div>
    </figure>
  </ktp-map>
  <a class="map-brand" href="/">Know This Place</a>
  <div class="map-id">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="/{city_slug}/">{esc(city_name)}</a>{CRUMB_SEP}
      <a href="/{city_slug}/{area_slug}/">{esc(area_name)}</a>
    </nav>
  </div>
</div>

<main>
  <section class="hero">
    <div>
      <h1>{esc(name)}</h1>
      <p class="sub">{esc(sub_text)}</p>
{tags}    </div>
{facade_media(rec, name, "media media-lift", "    ", note=STREETVIEW_NOTE, carousel=True)}
  </section>

{lead_html}{stats}
{body}</main>

<footer class="site-footer">
  <section class="sources">
    <h2>Sources</h2>
    <ul>
{sources_html(rec)}
    </ul>
  </section>
  <p class="feedback-cta">
    <a href="{feedback_url(name, rec['path'])}">Request an edit</a>
  </p>
  <p class="colophon">Know This Place is an
  <a href="{REPO}">open source</a> project by <a href="https://stanfordrosenthal.com">Stanford Rosenthal</a>.</p>
  <p class="land-ack">Created with care in Yelamu, also known as San Francisco, on the unceded, traditional Tribal lands of the Ramaytush &amp; Muwekma Ohlone people.</p>
</footer>
</body>
</html>
"""


# --------------------------------------------------------------------------
# Condominium buildings and their units
# --------------------------------------------------------------------------
# A condominium building has no parcel of its own: the assessor maps every
# flat as a parcel, so a 112-unit tower is 112 APNs on one point (issue #228).
# The building is still the page. It sits at its address, like any building,
# and its `data.json` carries what is the building's — the name, who designed
# it, its history, the roll's year built and use — plus `condominium.lots`,
# the unit parcels it is made of. Establishing that list is the judgement the
# datasets don't make for you; `seed_pages.py condo` proposes it from the roll
# and records how.
#
# Each unit is a sub-page one level down, `/<area>/<street>/<number>/unit-905/`,
# rendered from `unit.json` beside it: the unit's floor area, rooms, assessed
# value, last sale and its own permits. A different file from `data.json`, as
# places use `place.json`, so that every tool walking the tree for buildings
# (`rglob("data.json")` — the map, the stats, the corpus index) goes on
# counting buildings, not flats.
#
# Nothing is stated twice. The building page's totals — the units' combined
# assessed value and floor area — are read off the unit files at render time,
# the way a hub's list is read off its children. A permit is on one page or
# the other, by what DBI says it is for: one naming a unit of the building is
# that unit's, and the rest — the lobby, the roof, the street space, filed on
# whichever unit's lot DBI keeps the building's address on — are the
# building's (`assign_condo_permits`).
#
# Two things from the roll never print. The class "Condominium BMR" marks a
# below-market-rate unit, which says something about whoever lives in it,
# so a unit page carries no class at all. And no exemption: the homeowners'
# exemption says whether the owner lives there.
UNIT_FILE = "unit.json"
UNIT_DIR = re.compile(r"^unit-[a-z0-9-]+$")
# A unit page stays live and linked for the reader who wants that one flat,
# but it is kept out of search indexes and out of the sitemap (#757): some
# fourteen thousand near-identical pages of roll figures would weigh on how
# a search engine judges the building pages that carry the history. "follow"
# so a crawler that lands on one still walks on to its building.
UNIT_ROBOTS = '<meta name="robots" content="noindex, follow">'

# The closed vocabulary of a unit page. The building's facts are the
# building's: a unit carries only what differs from one flat to the next.
UNIT_KEYS = frozenset({
    "address", "path", "unit", "apn", "block", "lot", "parcel", "assessment",
    "permits", "permit_summary", "unknowns", "sources", "rendered",
})
UNIT_PARCEL_KEYS = frozenset({
    "rooms", "bathrooms", "bedrooms", "building_area_sqft", "basement_area_sqft",
})


def is_unit_dir(d: Path) -> bool:
    return bool(UNIT_DIR.match(d.name)) and (d / UNIT_FILE).is_file()


def unit_designation(property_location: str) -> str | None:
    """The unit the roll's fixed-width `property_location` names, unpadded:
    "…ST1903" → "1903", "…AV0101W" → "101W", "…ST0000A" → "A". A whole
    parcel reads "0000", which is no unit at all."""
    raw = (property_location or "")[32:].strip()
    if not raw or not raw.strip("0"):
        return None
    return re.sub(r"^0+(?=[0-9A-Za-z/])", "", raw).upper()


def roll_street_number(property_location: str) -> str:
    """The street number the roll files a parcel under: "0000 0999 GREEN…"
    → "999", "0000 0606ABUCHANAN…" → "606a"."""
    return (property_location or "")[5:10].strip().lstrip("0").lower()


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def unit_slugs(rows: list, building_number: str) -> dict:
    """{lot: directory name} for a building's unit rows, every one `unit-…`.

    A unit is named by its designation where the roll gives one, and by its
    own street number where it doesn't (two flats of a corner building at
    2223 and 2225, each the whole of its number). Where two units would share
    a name — "unit 1" at two street numbers — both are qualified by number,
    and a tie that survives that by lot.
    """
    def base(r):
        loc = r.get("property_location") or ""
        d, n = unit_designation(loc), roll_street_number(loc)
        if d:
            return _slug(d)
        return n if n and n != building_number else f"lot-{r['lot'].lower()}"
    names = {r["lot"]: base(r) for r in rows}
    counts = collections.Counter(names.values())
    for r in rows:
        if counts[names[r["lot"]]] > 1:
            n = roll_street_number(r.get("property_location") or "")
            # A name that is already the street number gains nothing by
            # repeating it: 232 O'Farrell Street's four airspace parcels are
            # all filed at 201 Powell Street, and go to the lot.
            names[r["lot"]] = (f"{n}-{names[r['lot']]}" if n and names[r["lot"]] != n
                               else names[r["lot"]])
    counts = collections.Counter(names.values())
    for r in rows:
        if counts[names[r["lot"]]] > 1:
            names[r["lot"]] = f"{names[r['lot']]}-lot-{r['lot'].lower()}"
    return {lot: f"unit-{n}" for lot, n in names.items()}


def unit_label(rec: dict) -> str:
    """What a unit page is headed by: "Unit 1903" where the roll names a
    unit, the unit's own street address where it doesn't."""
    if rec.get("unit"):
        return f"Unit {rec['unit']}"
    return page_title(rec)


def building_of(unit_rec: dict) -> dict:
    """The building a unit page belongs to: the `data.json` one level up."""
    here = ROOT / unit_rec["path"].strip("/")
    return json.loads((here.parent / "data.json").read_text(encoding="utf-8"))


def condo_units(rec: dict) -> list:
    """A condominium building's unit records, in the order of its lots.

    Read off the tree at render time, like a hub's children: a unit's facts
    live in its own `unit.json` and nowhere else.
    """
    lots = (rec.get("condominium") or {}).get("lots") or []
    if not lots:
        return []
    here = ROOT / rec["path"].strip("/")
    by_lot = {}
    for f in sorted(here.glob(f"unit-*/{UNIT_FILE}")):
        try:
            u = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue
        by_lot[u.get("lot")] = u
    return [by_lot[lot] for lot in lots if lot in by_lot]


def condo_view(rec: dict) -> dict:
    """A condominium building's record as the renderer reads it: its own
    facts, plus what it is the sum of.

    The units' assessed values add up to the building's, part by part. None
    of it is stored on the building, because each figure is already stated
    once, on a unit page.
    """
    units = condo_units(rec)
    if not units:
        return rec
    view = dict(rec)
    p = dict(rec.get("parcel") or {})
    p["units"] = len(rec["condominium"]["lots"])
    # A building divided into airspace parcels the roll does not call
    # condominiums: its "units" are parcels, not homes (`measurement_tags`).
    if not is_condo_building(rec):
        p["airspace"] = True
    view["parcel"] = p
    a = {}
    for _, key, _ in VALUE_PARTS:
        total = sum((u.get("assessment") or {}).get(key) or 0 for u in units)
        if total:
            a[key] = total
    years = {(u.get("assessment") or {}).get("roll_year") for u in units} - {None}
    if a and len(years) == 1:
        a["roll_year"] = years.pop()
        view["assessment"] = a
    return view


def condo_floor_area(units: list) -> int:
    return sum((u.get("parcel") or {}).get("building_area_sqft") or 0 for u in units)


def unit_specs(u: dict) -> str:
    """One unit's line in its building's grid: what the roll measures."""
    p = u.get("parcel") or {}
    bits = []
    if p.get("building_area_sqft"):
        bits.append(f"{p['building_area_sqft']:,} sq ft")
    if p.get("bedrooms"):
        bits.append(f"{p['bedrooms']} bd")
    if p.get("bathrooms"):
        bits.append(f"{p['bathrooms']} ba")
    return " · ".join(bits)


def condo_units_html(rec: dict, indent: str) -> str:
    """The building's units, linked the way a street hub links its numbers —
    a hub of its own, one level down. A tower has a hundred of them, so they
    sit in a grid of small cells rather than a list of rows: the unit, its
    own address where that is another number, and what the roll measures."""
    units = condo_units(rec)
    if not units:
        return ""
    number = rec["path"].strip("/").split("/")[-1]
    area_total = condo_floor_area(units)
    word = "unit" if is_condo_building(rec) else "parcel"
    lede = (f"{plural(len(units), word)} on the assessor's roll"
            + (f", {area_total:,} square feet between them" if area_total else "")
            + ". Each has a page of its own: its assessed value, last sale and "
              "permits.")
    items = []
    for u in units:
        label = unit_label(u)
        n = page_title(u).split(" ", 1)[0].lower()
        addr = (f'<span class="unit-addr">{esc(page_title(u))}</span>'
                if u.get("unit") and n != number else "")
        specs = unit_specs(u)
        items.append(f'{indent}    <li><a href="{esca(u["path"])}">{esc(label)}</a>'
                     + addr
                     + (f'<span class="unit-specs">{esc(specs)}</span>' if specs else "")
                     + "</li>")
    return (f'{indent}<section class="condo-units">\n'
            f'{indent}  <div class="section-head"><i class="hgi-stroke hgi-apartment"></i>'
            f'<h2>{word.capitalize()}s</h2></div>\n'
            f'{indent}  <p class="prose"><small>{esc(lede)}</small></p>\n'
            f'{indent}  <ul class="unit-grid">\n' + "\n".join(items)
            + f'\n{indent}  </ul>\n{indent}</section>\n')


def is_condo_building(bldg: dict) -> bool:
    """Whether a building with unit pages is a condominium, or one divided
    into airspace parcels the roll classes otherwise (an office, a shop, a
    hotel). Only a condominium's parcels are called condominium units."""
    return "condo" in ((bldg.get("parcel") or {}).get("property_class") or "").lower()


def unit_meta_description(rec: dict, bldg: dict, bheading: str) -> str:
    where = f"{unit_label(rec)}, {bheading}"
    if bheading != page_title(bldg):
        where += f" ({page_title(rec)})"
    kind = "one condominium unit" if is_condo_building(bldg) else "one parcel of the building"
    return (f"{where}, San Francisco: {kind} — floor area, "
            f"assessed value and permits from city records, fully cited.")


def render_unit_html(rec: dict) -> str:
    """A condominium unit's page, from its `unit.json` and its building's
    `data.json` one level up.

    The unit's own facts only: what the roll measures of the flat, its
    assessed value and last sale, its permits. Everything that is true of the
    whole building — the year it went up, who designed it, its district, its
    history — is the building page's, linked from the breadcrumb and the line
    under the heading.
    """
    bldg = building_of(rec)
    bheading = building_name(bldg) or page_title(bldg)
    # The street address leads the heading, the unit after it: the address is
    # what a reader arriving from a search or a letter has in hand.
    heading = (f"{page_title(rec)}, Unit {rec['unit']}" if rec.get("unit")
               else page_title(rec))
    title_full = heading if bheading == page_title(bldg) else f"{heading}, {bheading}"
    desc = unit_meta_description(rec, bldg, bheading)
    lat, lng = bldg["coordinates"]["lat"], bldg["coordinates"]["lng"]
    zip_code = bldg["address"].rsplit(" ", 1)[-1]
    city_slug, area_slug, street_slug_, number, _ = rec["path"].strip("/").split("/")
    city_name = " ".join(w.capitalize() for w in city_slug.split("-"))
    area_name = " ".join(w.capitalize() for w in area_slug.split("-"))
    street_name = page_title(bldg).split(" ", 1)[1]
    bpath = f"/{city_slug}/{area_slug}/{street_slug_}/{number}/"
    # The line under the heading says whose unit this is: the building's name
    # where it has one, and the building's address where the unit's is
    # another number. The heading already carries the street address.
    sub_bits = ["Condominium unit" if is_condo_building(bldg) else "Parcel"]
    if building_name(bldg):
        sub_bits.append(f"in {bheading}")
    elif page_title(rec) != page_title(bldg):
        sub_bits.append(f"in {page_title(bldg)}")
    sub_text = " ".join(sub_bits)
    crumb_name = bheading

    view = dict(rec, coordinates=bldg["coordinates"])
    has_panels = bool(glance_panel_html(view, ""))
    has_main = bool(timeline_html(view, "").count('<li class="vtl-item"') > 1)
    use_cols = has_panels and has_main
    ind = "      " if use_cols else "  "
    panels = glance_panel_html(view, ind)
    timeline = timeline_html(view, ind)
    if use_cols:
        body = ('  <div class="cols">\n    <div class="main">\n' + timeline
                + '    </div>\n\n    <aside class="aside">\n' + panels
                + '    </aside>\n  </div>\n')
    else:
        body = timeline + ("\n" if timeline and panels else "") + panels

    street_addr_plain = page_title(rec).replace("–", "-")
    ld = {
        "@context": "https://schema.org",
        "@type": "Accommodation",
        "name": title_full,
        "url": f"{SITE}{rec['path']}",
        "address": {"@type": "PostalAddress", "streetAddress": street_addr_plain
                    + (f" #{rec['unit']}" if rec.get("unit") else ""),
                    "addressLocality": city_name, "addressRegion": "CA",
                    "postalCode": zip_code, "addressCountry": "US"},
        "containedInPlace": {"@type": "Place", "name": bheading,
                             "url": f"{SITE}{bpath}"},
        "description": desc,
    }
    crumbs_ld = breadcrumb_ld([
        (city_name, f"/{city_slug}/"),
        (area_name, f"/{city_slug}/{area_slug}/"),
        (street_name, f"/{city_slug}/{area_slug}/{street_slug_}/"),
        (crumb_name, bpath),
        (unit_label(rec), None),
    ])
    crumb_meta = " · ".join(x for x in (
        (f"Block {rec['block']}, Lot {rec['lot']}"
            if rec.get("block") and rec.get("lot") else ""),
        f"ZIP {zip_code}") if x)

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(head_title(f"{title_full}, {city_name}", f"{heading}, {city_name}"))}</title>
  <meta name="description" content="{esca(desc)}">
  <link rel="canonical" href="{SITE}{rec['path']}">
  {UNIT_ROBOTS}
{data_link(rec['path'], 'unit.json')}
{ICON_LINKS}
{CSS_LINK}
{HUGEICONS_LINK}
  <script type="module" src="/shared/site.js"></script>
{ld_block(ld)}
{ld_block(crumbs_ld)}
</head>
<body>
<div class="map-shell">
  <ktp-map location="{lat},{lng}" label="{esca(bheading)}">
    <figure class="media media-map">
      <div class="media-empty" data-nosnippet>
        <span class="ic ic-pin"></span>
        <span>{lat:.4f}, {'−' if lng < 0 else ''}{abs(lng):.4f}</span>
        <small>The map of the surrounding blocks draws here with JavaScript on.</small>
      </div>
    </figure>
  </ktp-map>
  <a class="map-brand" href="/">Know This Place</a>
  <div class="map-id">
    <nav class="breadcrumb" aria-label="Breadcrumb">
      <a href="/{city_slug}/">{esc(city_name)}</a>{CRUMB_SEP}
      <a href="/{city_slug}/{area_slug}/">{esc(area_name)}</a>{CRUMB_SEP}
      <a href="/{city_slug}/{area_slug}/{street_slug_}/">{esc(street_name)}</a>{CRUMB_SEP}
      <a href="{bpath}">{esc(crumb_name)}</a>
    </nav>
    <p class="crumb-meta">{esc(crumb_meta)}</p>
  </div>
</div>

<main>
  <section class="hero">
    <div>
      <h1>{esc(heading)}</h1>
      <p class="sub">{esc(sub_text)}</p>
      <ul class="tags">
{tags_html(view)}
      </ul>
{value_figure_html(view, "      ")}    </div>
{facade_media(view, bheading, "media media-lift", "    ", note=STREETVIEW_NOTE, carousel=True)}
  </section>

{body}</main>

<footer class="site-footer">
  <section class="sources">
    <h2>Sources</h2>
    <ul>
{sources_html(rec)}
    </ul>
  </section>
  <p class="feedback-cta">
    <a href="{feedback_url(title_full, rec['path'])}">Request an edit</a>
  </p>
  <p class="colophon">Know This Place is an
  <a href="{REPO}">open source</a> project by <a href="https://stanfordrosenthal.com">Stanford Rosenthal</a>.</p>
  <p class="land-ack">Created with care in Yelamu, also known as San Francisco, on the unceded, traditional Tribal lands of the Ramaytush &amp; Muwekma Ohlone people.</p>
</footer>
</body>
</html>
"""


# --------------------------------------------------------------------------
# Inventory
# --------------------------------------------------------------------------
def build_inventory(data: dict) -> list:
    """One row per parcel: its addresses, its roll record, and a verdict."""
    roll_by_parcel = {r["parcel_number"]: r for r in data["roll"] if r.get("parcel_number")}
    groups: dict = collections.defaultdict(list)
    for r in data["eas"]:
        pn = r.get("parcel_number")
        if pn and street_slug(r.get("street_name"), r.get("street_type")) \
                and r.get("latitude") and r.get("longitude"):
            groups[pn].append(r)

    rows = []
    for pn, addrs in groups.items():
        # EAS can hold two records for the same street number with marginally
        # different geocodes; break the tie on base ID so a re-run picks the
        # same one and coordinates don't drift between runs.
        addrs.sort(key=lambda a: (num_key(a.get("address_number", "")),
                                  a.get("eas_baseid", "")))
        # A corner parcel carries addresses on two streets. File it under the
        # street holding the most of them, and range only within that street —
        # otherwise "700–3999" would span two different roads.
        # A few streets have no type at all in EAS — Broadway, The Embarcadero,
        # Via Bufano — so the key has to tolerate a missing one.
        by_street: dict = collections.defaultdict(list)
        for a in addrs:
            by_street[(a["street_name"], a.get("street_type", ""))].append(a)
        (sname, stype), on_street = max(
            by_street.items(),
            key=lambda kv: (len(kv[1]), -num_key(kv[1][0].get("address_number", ""))[0]))
        lead = on_street[0]
        row = {
            "apn": pn,
            "street_slug": street_slug(sname, stype),
            "street_name": sname,
            "street_type": stype,
            "street_display": street_display(sname, stype),
            # EAS can hold more than one row for the same street number on a
            # parcel; dedupe or the range comes out as "3656–3656".
            "numbers": sorted({a.get("address_number", "") for a in on_street}, key=num_key),
            "other_street_addresses": [
                " ".join(x for x in (a["address_number"], a["street_name"],
                                     a.get("street_type", "")) if x)
                for a in addrs
                if (a["street_name"], a.get("street_type", "")) != (sname, stype)],
            "lat": float(lead["latitude"]),
            "lng": float(lead["longitude"]),
            # Every address point on the parcel, not just the lead one, so
            # `attach_permits` can measure a permit against the parcel's real
            # extent. Most parcels are one building and these points sit on top
            # of each other; APN 1300001 is the whole Presidio and has 741 of
            # them spread over two kilometres.
            "points": [(float(a["latitude"]), float(a["longitude"])) for a in addrs],
            "zip": lead.get("zip_code"),
            "eas_baseid": lead.get("eas_baseid"),
            "supervisor": lead.get("supervisor"),
            "roll": roll_by_parcel.get(pn),
            "permits": [],
        }
        row["status"] = classify(row)
        rows.append(row)
    return rows


# How far a permit's own geocode may sit from the parcel's address points
# before it is treated as belonging to some other building. Generous on
# purpose: DBI's point and EAS's point for the same address routinely differ by
# a hundred metres or so, and the failure this guards against — a permit filed
# on a *different street of the same name* — misses by kilometres, not by
# blocks. Measured against block 1300 (the Presidio) the legitimate permits sit
# at most 107m out while the foreign ones land at 3.3km and 4.0km.
PERMIT_MAX_DRIFT_M = 250.0


def _metres(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    """Flat-earth distance. Fine over the few kilometres that separate two SF parcels."""
    return math.hypot((lat1 - lat2) * 111320.0,
                      (lng1 - lng2) * 111320.0 * math.cos(math.radians(lat1)))


def permit_near(p: dict, points: list) -> bool:
    """Is this permit's own geocode consistent with the parcel's address points?

    DBI's block and lot are not trustworthy on their own. San Francisco has
    several streets of the same name — the Presidio keeps its own Montgomery
    Street, Lincoln Boulevard and Mason Street alongside the downtown ones, and
    Treasure Island repeats names too — and DBI resolves an address to a parcel
    with the same ambiguity this seeder has to avoid. Thirteen permits for 101
    Montgomery Street in the Financial District are stamped block 1300 lot 001,
    which is the Presidio; four for 640 Mason Street on Nob Hill are stamped the
    same way. Nothing in the permit row's block, lot, street name or number
    separates those from the real thing. Its coordinates do.

    A permit with no point cannot be judged and is kept: 3,286 of DBI's 1.29m
    rows have no `location`, and dropping an old permit for being old is a worse
    error than the one this is preventing.
    """
    loc = (p.get("location") or {}).get("coordinates")
    if not loc or not points:
        return True
    lng, lat = loc[0], loc[1]
    return any(_metres(lat, lng, a, b) <= PERMIT_MAX_DRIFT_M for a, b in points)


def attach_permits(inv: list, permits: list) -> None:
    """Join permits onto parcels by block+lot, and by street address as a fallback.

    The fallback is not, as it once claimed, for records that carry an address
    but no block/lot: every one of DBI's 1.29m permit rows has both, and the
    corpus is fetched with `block in (...)` anyway, so a block-less row could
    never reach here. What it actually recovers is a permit filed against a
    *different* lot for the same street address — a retired lot number from
    before a block was re-parcelized, or a neighbouring lot in the same
    development. That is worth keeping, but it has to be matched on the whole
    street identity: keyed on name and number alone, "101 MONTGOMERY" matches
    two streets on opposite sides of the city, and Kirkwood Avenue's numbers
    recur across twenty lots.

    Both joins are then filtered through `permit_near`, because the block+lot
    join is no safer than the fallback — DBI mis-resolves duplicated street
    names into the block field itself.
    """
    by_bl: dict = collections.defaultdict(list)
    by_addr: dict = collections.defaultdict(list)
    for p in permits:
        by_bl[(p.get("block"), (p.get("lot") or "").lstrip("0"))].append(p)
        by_addr[((p.get("street_name") or "").upper().strip(),
                 (p.get("street_number") or "").lstrip("0"))].append(p)

    for row in inv:
        if row["status"] != "seedable":
            continue
        roll = row["roll"]
        points = row.get("points") or [(row["lat"], row["lng"])]
        want_type = type_key(row.get("street_type"))
        cands = list(by_bl.get((roll.get("block"), (roll.get("lot") or "").lstrip("0")), []))
        for n in row["numbers"]:
            for p in by_addr.get((row["street_name"].upper(), n.lstrip("0")), []):
                got = type_key(p.get("street_suffix"), permit=True)
                # "" is DBI declining to record a suffix, not a claim that the
                # street has none, so it matches whatever the parcel is on.
                if got and got != want_type:
                    continue
                cands.append(p)
        seen, plist = set(), []
        for p in cands:
            pn = p.get("permit_number")
            if not pn or pn in seen or not permit_near(p, points):
                continue
            seen.add(pn)
            plist.append(p)
        row["permits"] = plist


def assessor_numbers(roll: dict) -> list:
    """Street numbers as the assessor writes them, e.g. ['30B', '30A'].

    `property_location` packs two street numbers into fixed five-character
    fields — "0030B0030AABBEY ST0000" is 30B and 30A. EAS gives both of those
    parcels the bare number 30, so this is the only field that tells them apart.
    """
    loc = roll.get("property_location") or ""
    out = []
    for i in (0, 5):
        field = loc[i:i + 5]
        m = re.fullmatch(r"(\d{4})([A-Z ])", field)
        if m and int(m.group(1)):
            out.append(f"{int(m.group(1))}{m.group(2).strip()}")
    return out


def classify(row: dict) -> str:
    roll = row["roll"]
    if roll is None:
        return "no-roll-record"
    # Condominium parcels are individual units with their own APN, not
    # buildings. AGENTS.md says skip them and flag for a human.
    #
    # The class code alone does not prove a unit stack: it also sits on old
    # single-address parcels that were condominium-mapped and never split, and
    # those are buildings. A research manifest may therefore carry
    # `sole_parcel_for_address`, set only where the resolver checked the
    # stronger thing — that EAS puts the recorded numbers on this parcel and no
    # other, so there is no stack of units to defer. Nothing else may set it.
    if roll.get("property_class_code_definition") == "Condominium":
        if not row.get("sole_parcel_for_address"):
            return "condo-unit"
    return "seedable"


# --------------------------------------------------------------------------
# Hub pages
# --------------------------------------------------------------------------
def district_of(rec: dict) -> dict:
    """The page's historic district, whichever shape it's recorded in.

    Generated pages put it at the top level; some earlier hand-authored pages
    nest it under `historic_status.district` instead. Two pages used to put
    every district the parcel stands in — the panel's and the overlaps both —
    in one `historic_districts` list; issue #148 split those into
    `historic_district` (the panel's) and `also_in_districts` (the rest), so
    a page's own district and its overlaps are always those two keys now.
    """
    return (rec.get("historic_district")
            or (rec.get("historic_status") or {}).get("district")
            or {})


def overlapping_districts(rec: dict) -> list:
    """The districts this parcel stands in beyond the one the panel names."""
    return rec.get("also_in_districts") or []


def range_label(address_range) -> str:
    """Render an `address_range` value as hub link text, whatever shape it's in.

    `build_record` always writes a ready-to-use string ("100–102"), but a
    hand-edited page's data.json may instead carry a {low, high, ...} object
    (AGENTS.md only says to "record the range... under address_range", not
    which shape). Without this, a dict's Python repr leaks straight into the
    rendered Markdown link text.
    """
    if isinstance(address_range, dict):
        low, high = address_range.get("low"), address_range.get("high")
        if low is not None and high is not None and low != high:
            return f"{low}–{high}"
        return str(low if low is not None else address_range)
    return address_range


# Matched case-insensitively against each H2 heading. "documented so far" is
# a suffix match rather than an exact string because plenty of street hubs
# predate a wording change in `write_street_hub` and still read "Buildings
# documented so far" — that's a stale label on an otherwise plain generated
# list, not hand-written content, and must not block a routine rebuild.
KNOWN_STREET_HUB_SECTIONS = (re.compile(r"documented so far$", re.I),
                             re.compile(r"^not yet covered$", re.I))


def hub_extra_sections(hub_dir: Path, known) -> list:
    """H2 section headings in an existing hub that its generator didn't write.

    A hand-edited hub can grow sections a plain lead+list template has no room
    for — "The street itself", "Sources" — see `AGENTS.md`'s note that an
    existing page "is only ever edited by hand." A hub writer has no way to
    merge those back in, so it must detect them and refuse to overwrite rather
    than silently deleting them.
    """
    md = hub_dir / "index.md"
    if not md.exists():
        return []
    headings = re.findall(r"^## (.+)$", md.read_text(encoding="utf-8"), re.M)
    return [h for h in headings if not any(pat.search(h) for pat in known)]


def hub_hand_sections(hub_dir: Path, known) -> list:
    """`[(heading, [body line, …]), …]` for the sections a person wrote.

    The companion to `hub_extra_sections`, which only names them. A street's
    own record — when its lots were divided, the 1922 order that graded it, the
    corner the Market Street extension took — is a fact about the street and
    has no building page to sit on, so the hub is where it goes. Carrying it
    through a rebuild is what lets the hub stay generated: the alternative is
    the generator refusing the street and its `index.html` being committed as
    the only copy of the prose, which is what the Mars Street and Danvers Street
    hubs were before this read them.
    """
    md = hub_dir / "index.md"
    if not md.exists():
        return []
    out, body = [], None
    for line in md.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## (.+)$", line)
        if m:
            body = []
            if not any(pat.search(m.group(1)) for pat in known):
                out.append((m.group(1), body))
            continue
        if body is not None:
            body.append(line)
    return [(h, _strip_blanks(b)) for h, b in out]


def _strip_blanks(lines: list) -> list:
    """A section body without the blank lines around it."""
    while lines and not lines[0].strip():
        lines = lines[1:]
    while lines and not lines[-1].strip():
        lines = lines[:-1]
    return lines


MD_LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
# Matched after escaping, which is why these look for the escaped brackets —
# and why the URL body is "anything up to the closing one" rather than a
# character class: a query string escapes its own separators to `&amp;`.
MD_AUTOLINK = re.compile(r"&lt;(https?://(?:(?!&gt;).)+)&gt;")
# The shape a hand-written Sources bullet ends in: the query URL, then the date
# it was read. An address page's footer prints exactly that as one link, so a
# hub's does too rather than spelling a query string out across the page.
MD_SOURCE_LINK = re.compile(r"&lt;(https?://(?:(?!&gt;).)+)&gt;\s*"
                            r"\(retrieved (\d{4}-\d{2}-\d{2})\)")
MD_STRONG = re.compile(r"\*\*([^*]+)\*\*")
MD_EM = re.compile(r"(?<!\*)\*([^*]+)\*(?!\*)")


def md_inline(text: str) -> str:
    """The inline markdown a hub's hand-written prose actually uses.

    Deliberately not a markdown implementation: links, autolinks, bold and
    italics are what the sections in the corpus contain, and anything wider
    would be a parser to maintain for no page's benefit.
    """
    return md_inline_escaped(esc(text))


def md_inline_escaped(out: str) -> str:
    """`md_inline`'s markup pass, on text that is already escaped."""
    out = MD_LINK.sub(lambda m: f'<a href="{esca(html.unescape(m.group(2)))}">'
                                f'{m.group(1)}</a>', out)
    out = MD_AUTOLINK.sub(lambda m: f'<a href="{esca(html.unescape(m.group(1)))}">'
                                    f'{m.group(1)}</a>', out)
    out = MD_STRONG.sub(r"<b>\1</b>", out)
    return MD_EM.sub(r"<em>\1</em>", out)


def hub_source_line(item: str) -> str:
    """One hand-written Sources bullet, as the footer's own citation shape."""
    # Before the general inline pass, which would otherwise autolink the URL
    # under its own spelling and leave the date behind as bare text.
    out = MD_SOURCE_LINK.sub(
        lambda m: f'<a href="{esca(html.unescape(m.group(1)))}">'
                  f'retrieved {m.group(2)}</a>', esc(item))
    return md_inline_escaped(out)


def md_list_items(lines: list) -> list:
    """Just the bullets, unwrapped — a hand-written Sources section is a list."""
    items: list = []
    for line in lines:
        stripped = line.strip()
        if stripped.startswith("- "):
            items.append(stripped[2:])
        elif stripped and items:
            items[-1] += " " + stripped
    return items


def md_block_html(lines: list, indent: str) -> str:
    """Bullet lists and paragraphs, the two shapes a hand-written section has.

    A list item may wrap onto indented continuation lines, and so may a
    paragraph; both are joined back into one line before rendering, because the
    hard wrapping in `index.md` is a courtesy to whoever edits the file and
    means nothing in the output.
    """
    blocks, cur, kind = [], [], None
    for line in [*lines, ""]:
        stripped = line.strip()
        if not stripped:
            if cur:
                blocks.append((kind, cur))
            cur, kind = [], None
            continue
        if stripped.startswith("- "):
            if kind != "ul":
                if cur:
                    blocks.append((kind, cur))
                cur, kind = [], "ul"
            cur.append(stripped[2:])
        elif kind == "ul" or (kind == "p" and cur):
            cur[-1] += " " + stripped          # a wrapped continuation line
        else:
            cur, kind = [stripped], "p"
    out = []
    for k, items in blocks:
        if k == "ul":
            rows = "\n".join(f"{indent}  <li>{md_inline(i)}</li>" for i in items)
            # `.prose` is the measure, and nothing else — the browser's own
            # bullets and indent are what a plain list wants, so this needs no
            # rule of its own in the stylesheet.
            out.append(f'{indent}<ul class="prose">\n{rows}\n{indent}</ul>')
        else:
            out += [f'{indent}<p class="prose">{md_inline(i)}</p>' for i in items]
    return "\n".join(out) + "\n" if out else ""


def hub_lead(street_dir, fallback: str) -> str:
    """Reuse the hand-written intro from a street's existing index.md.

    A street hub's prose is a human's, and rebuilding the list of buildings
    beneath it must not throw that away. The first paragraph after the heading
    is the lead; if there isn't one, fall back to a plain generated sentence.
    """
    md = street_dir / "index.md"
    if not md.exists():
        return fallback
    para: list = []
    for line in md.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            if para:
                break
            continue
        # A hub written in an older format opens with its list and no lead
        # paragraph. Reading the first list item as the lead splices the whole
        # list into one line and leaves a duplicate list below it.
        if stripped.startswith(("- ", "* ", "1. ")):
            break
        if not stripped:
            if para:
                break
            continue
        para.append(stripped)
    return " ".join(para) if para else fallback


def hook_for(rec: dict, with_district: bool = True) -> str:
    """The page's one-line description for a hub's list.

    `with_district` is off on a historic-district hub, where naming the
    district on every line would repeat the page's own headline — and would
    name the *wrong* district for a building that stands in two.
    """
    # A hand-written hook in data.json always wins over a generated one.
    if rec.get("hook"):
        return rec["hook"]
    p = rec.get("parcel", {})
    year = p.get("year_built")
    # "A 1900 house" would state the roll's placeholder as a date.
    if is_roll_floor(year):
        year = None
    btype = page_type(rec).lower()
    article = article_for(year, btype).capitalize()
    head = f"{article} {year} {btype}" if year else f"{article} {btype}"
    dist = district_of(rec).get("name") if with_district else None
    if dist:
        head += f" in the {dist}"
    wp = work_phrase(rec.get("permits", []))
    if wp:
        phrase, yr = wp
        return f"{head}, with {phrase} permitted in {yr}."
    years = sorted((x.get("filed") or "")[:4] for x in rec.get("permits", []) if x.get("filed"))
    if len(years) > 1 and years[0] != years[-1]:
        return f"{head}, with permit records from {years[0]} to {years[-1]}."
    if years:
        return f"{head}, with one permit record from {years[0]}."
    # No permits: the page's own spec list says so. Repeating it on every line
    # of a hub would be noise, so the hook is just what the building is.
    return f"{head}."


# --------------------------------------------------------------------------
# Nearby streets
# --------------------------------------------------------------------------
# The street-hub counterpart to `nearby_html`. Address pages get their lateral
# links from `shared/nearby.json` because `render_html` sees one `data.json`
# and nothing else; a street hub is already built from the whole directory
# beneath it, and its neighbors are one level up, so this reads the
# neighborhood off the tree instead of needing a committed index.
NEARBY_STREET_MAX = 6


# "12Th", "9Th" — a capital letter directly after a digit, which is `str.title()`
# applied to an ordinal and never how a street is written.
TITLECASED_ORDINAL = re.compile(r"\d[A-Z]")


def street_display_name(recs: list) -> str:
    """The street's name, as its own pages spell it — the commonest spelling.

    Taken off the addresses rather than the slug, because the address carries
    the city's official name ("Third Street", not "3rd Street"). But a street's
    pages do not always agree: 9th Street in South of Market spells itself
    "9th Street" 18 times, "9Th Street" 5 and "Ninth Street" 3 across its 26
    pages. Reading the name off whichever page came first made the name a fact
    about directory order — nondeterministic wherever the list was unsorted
    (`street_summary` was, so a neighborhood hub's street names came out
    differently on APFS and on ext4), and wrong even when it was sorted,
    because the lowest-numbered page on a street is sometimes a corner
    building addressed on the cross street. That is how
    `/east-cut/minna-street/` came to be published titled "Mission Street".

    A spelling a title-caser mangled does not get a vote. "12Th Street" is what
    `str.title()` does to "12th", and an uppercase letter straight after a
    digit is never how a street is written — so those are set aside before the
    count rather than allowed to win it, which they otherwise do: South of
    Market's 11th Street carries "11Th" on three pages and "11th" on two. They
    are counted only if a street has nothing else.

    A tie then goes to the lowest-numbered page, so `recs` must arrive in
    `num_key` order. Where a tie decides it the two spellings genuinely
    contradict each other, and one of them is bad data rather than a naming
    question this function can settle.
    """
    names = [page_title(r).split(" ", 1)[1] for r in recs]
    clean = [n for n in names if not TITLECASED_ORDINAL.search(n)] or names
    counts = collections.Counter(clean)
    top = max(counts.values())
    return next(n for n in clean if counts[n] == top)


@functools.lru_cache(maxsize=8)
def _street_geometry(area_dir: str) -> dict:
    """slug -> (display, count, (lat, lng) centroid, ((lat, lng), ...)).

    One pass over a neighborhood, cached, because `write_street_hub` is called
    once per street and every call wants the same answer. Streets with no
    documented building, and buildings with no coordinates, are left out —
    a street that contributes nothing to the geometry can't be ranked against
    and can't be ranked.
    """
    out = {}
    for street_dir in sorted(Path(area_dir).iterdir()):
        if not street_dir.is_dir():
            continue
        recs = []
        for d in sorted(street_dir.iterdir(), key=lambda x: num_key(x.name)):
            f = d / "data.json"
            if d.is_dir() and f.exists():
                recs.append(json.loads(f.read_text(encoding="utf-8")))
        if not recs:
            continue
        pts = tuple((c["lat"], c["lng"]) for c in
                    (r.get("coordinates") or {} for r in recs)
                    if c.get("lat") is not None and c.get("lng") is not None)
        if not pts:
            continue
        # The display name comes off the addresses on the street, not off the
        # slug — the same choice `write_street_hub` makes for its own <h1>, so
        # a link's text matches the page it lands on.
        disp = street_display_name(recs)
        centroid = (sum(p[0] for p in pts) / len(pts),
                    sum(p[1] for p in pts) / len(pts))
        out[street_dir.name] = (disp, len(recs), centroid, pts)
    return out


@functools.lru_cache(maxsize=8)
def _nearby_streets(area_dir: str) -> dict:
    """slug -> ((slug, display, count), ...), nearest first, capped.

    Distance between two streets is the shorter of "how far is A's centre from
    the nearest building on B" and the same measured the other way. Centre to
    centre would be cheaper but reads badly on a long street: Mission Street's
    centroid sits in the middle of the neighborhood, so a centre-to-centre
    ranking would hide it from every street near the edges that it in fact
    runs straight past. Taking the nearer of the two measurements keeps the
    *distance* symmetric while letting a long street be near everything it
    actually passes; the cap is still one-sided, so a street on a crowded
    corner can appear on a quiet street's list without returning the favour.

    Cost is streets x buildings per neighborhood, about 1.2M distance
    calculations for the whole city, all of it inside one cached pass.
    """
    geom = _street_geometry(area_dir)
    slugs = sorted(geom)
    reach = {}  # (a, b) -> distance from a's centroid to b's nearest building
    for a in slugs:
        lat, lng = geom[a][2]
        for b in slugs:
            if b != a:
                reach[(a, b)] = min(_metres(lat, lng, y, x) for y, x in geom[b][3])
    out = {}
    for a in slugs:
        ranked = sorted(((min(reach[(a, b)], reach[(b, a)]), b) for b in slugs
                         if b != a))[:NEARBY_STREET_MAX]
        if ranked:
            out[a] = tuple((b, geom[b][0], geom[b][1]) for _d, b in ranked)
    return out


def nearby_streets_html(street_dir: Path, ctx: dict, indent: str) -> str:
    """The streets a reader standing on this one could walk to.

    Deliberately not the `<a>…</a><br><span class="hook">` pairing:
    `validate.hub_html_items` reads a hub's generated list back out of exactly
    that markup and `check_hub_sync` then demands the same item in the hub's
    `index.md`. Street hubs *are* hub-synced, so a nearby list written that way
    would either fail the check or force generated content into the file that
    exists to hold a person's prose. Staying off the pattern keeps `index.md`
    for prose — the same choice `nearby_html` makes on address pages.
    """
    entries = _nearby_streets(str(street_dir.parent)).get(street_dir.name)
    if not entries:
        return ""
    out = [f'{indent}<section class="nearby">',
           f'{indent}  <div class="section-head"><span class="ic ic-pin"></span>'
           f'<h2>Nearby streets</h2></div>',
           f'{indent}  <ul class="place-list">']
    for slug, disp, count in entries:
        out.append(
            f'{indent}    <li><a href="/{ctx["city"]}/{ctx["area"]}/{slug}/">'
            f'{esc(disp)}</a>\n{indent}      <span class="pill pill-muted">'
            f'{count:,} {"building" if count == 1 else "buildings"}'
            f'</span></li>')
    out += [f'{indent}  </ul>', f'{indent}</section>']
    return "\n".join(out) + "\n"


def write_street_hub(street_dir: Path, ctx: dict, skipped: dict = None) -> bool:
    """Rebuild a street's index.md + index.html from the pages beneath it.

    Returns whether there was a street hub to write — False for a directory
    holding no pages yet.

    Sections a person wrote are carried through rather than overwritten: they
    are read out of `index.md`, written back to it verbatim, and rendered into
    `index.html` — a "Sources" section into the footer where an address page
    puts its own, everything else into the main column above the building list.
    So the hub stays generated no matter what a street's own record has grown,
    and no street's `index.html` has to be committed to keep its prose.

    The "Nearby streets" list is a fact about the whole neighborhood, so
    rebuilding one street hub after seeding leaves its neighbors' lists a page
    behind — `hubs` over the neighborhood is what brings them level, the same
    way `build_link_index.py` catches `shared/nearby.json` up to new pages.
    """
    hand = hub_hand_sections(street_dir, KNOWN_STREET_HUB_SECTIONS)
    hand_sources = [b for h, b in hand if h.strip().lower() == "sources"]
    hand_main = [(h, b) for h, b in hand if h.strip().lower() != "sources"]
    recs = []
    for d in sorted(street_dir.iterdir(), key=lambda x: num_key(x.name)):
        f = d / "data.json"
        if d.is_dir() and f.exists():
            recs.append(json.loads(f.read_text()))
    if not recs:
        return False
    slug = street_dir.name
    disp = street_display_name(recs)  # off the addresses, not the slug
    path = f"/{ctx['city']}/{ctx['area']}/{slug}/"
    area_name = " ".join(w.capitalize() for w in ctx["area"].split("-"))
    city_name = " ".join(w.capitalize() for w in ctx["city"].split("-"))

    years = sorted(r["parcel"]["year_built"] for r in recs if r.get("parcel", {}).get("year_built"))
    in_district = sum(1 for r in recs if district_of(r).get("name"))
    districts = collections.Counter(district_of(r)["name"]
                                    for r in recs if district_of(r).get("name"))
    # What DBI holds, not what each page shows — a tower's page carries the
    # largest filings and states the full count in its `permit_summary`.
    n_permits = sum((r.get("permit_summary") or {}).get("count_on_file")
                    or len(r.get("permits", [])) for r in recs)

    entries = []
    for r in recs:
        addr_range = r.get("address_range")
        number = range_label(addr_range) if addr_range else r["path"].strip("/").split("/")[-1]
        entries.append((number, r["path"].strip("/").split("/")[-1], page_title(r), hook_for(r),
                        building_name(r), named_icon(r)))

    tiles = [("ic-home", f"{len(recs):,}", "Buildings documented")]
    if years:
        span = (f"{years[0]}<small>–{years[-1]}</small>" if years[0] != years[-1]
                else f"{years[0]}")
        tiles.append(("ic-calendar", span, "Construction dates"))
    tiles.append(("ic-permit", f"{n_permits:,}", "Permit records"))
    if in_district:
        tiles.append(("ic-plan", f"{in_district:,}", "In a historic district"))

    # The fallback never claims completeness: a street seeded from a *thematic*
    # list — the buildings named in a city inventory, say — holds a handful of
    # its parcels, not all of them, and "every parcel on Howard Street" is then
    # false. Say what is here instead.
    lead = hub_lead(street_dir, f"The parcels on {disp} documented here so far, "
                                f"from the city's address, assessor and permit "
                                f"records.")

    # What this street has that isn't a page, and why — replaces the hand-kept
    # "not yet covered" note with counts straight from the classifier.
    SKIP_WORDS = {
        "condo-unit": "condominium parcels, which are individual units rather than "
                      "buildings and are held back until the building each belongs to "
                      "can be established",
        "no-roll-record": "parcels with no record in the assessor's roll",
    }
    uncovered = []
    for status, phrase in SKIP_WORDS.items():
        n = (skipped or {}).get(status, 0)
        if n:
            uncovered.append(f"{n} {phrase}")

    # The building-by-building list is not written here: it's generated wholesale
    # from each child's data.json on every rebuild and carries no hand content of
    # its own (#151) — index.html is its only copy. What stays in index.md is
    # what a person could actually have written: the lead above, and this note.
    md = [f"# {disp}", "", lead, ""]
    if uncovered:
        md += ["## Not yet covered", "",
               "Also on this street: " + "; ".join(uncovered) + ".", ""]
    md += ["Pages are generated from the DataSF datasets listed in each page's",
           "Sources footer, and are corrected by hand as readers write in.", ""]
    # After the generated template, not inside it: a hub with no hand-written
    # section then reads exactly as it did before this could carry one.
    for heading, body in hand_main:
        md += [f"## {heading}", "", *body, ""]
    for body in hand_sources:
        md += ["## Sources", "", *body, ""]
    (street_dir / "index.md").write_text("\n".join(md), encoding="utf-8")

    stat_html = "\n".join(
        f'    <div class="stat">{icon_html(i)}<span class="stat-val">{v}</span>'
        f'<span class="stat-label">{esc(l)}</span></div>' for i, v, l in tiles)
    list_html = "\n".join(
        f'        <li><a href="{href}/">{named_link_text(name, icon, title)}</a><br>\n'
        f'          <span class="hook">{esc(hook)}</span></li>'
        for _n, href, title, hook, name, icon in entries)
    aside = ""
    if districts:
        rows = "\n".join(
            f'          <li>{district_hub_link(ctx["city"], name, name)}<br>\n'
            f'            <span class="hook">{count:,} building{"" if count == 1 else "s"}</span></li>'
            for name, count in districts.most_common())
        aside += (f'      <section>\n'
                  f'        <div class="section-head"><i class="hgi-stroke hgi-castle-02"></i>'
                  f'<h2>Historic districts</h2></div>\n'
                  f'        <ul class="place-list place-list-districts">\n{rows}\n        </ul>\n'
                  f'      </section>\n')
    if uncovered:
        aside += (f'      <section class="panel">\n'
                  f'        <h3>Not yet covered</h3>\n'
                  f'        <p>Also on this street: {esc("; ".join(uncovered))}.</p>\n'
                  f'      </section>\n')
    desc = (f"Building-by-building pages for {disp} in {city_name}: {len(recs):,} "
            f"{'parcel' if len(recs) == 1 else 'parcels'} with permits, "
            f"assessments and historic status, fully cited.")
    cols_open, cols_close = "", ""
    if aside:
        cols_open = '  <div class="cols">\n    <div class="main">\n'
        cols_close = f'    </div>\n\n    <aside class="aside">\n{aside}    </aside>\n  </div>\n'
    nearby = nearby_streets_html(street_dir, ctx, "  ")
    # The street's own record, above the buildings: what a reader wants first
    # from a hub that has one is the street, and the list is what they scroll to.
    hand_html = "".join(
        f'      <div class="section-head"><span class="ic ic-clock"></span>'
        f'<h2>{esc(heading)}</h2></div>\n{md_block_html(body, "      ")}\n'
        for heading, body in hand_main)
    sources_block = ""
    if hand_sources:
        rows = "\n".join(f"      <li>{hub_source_line(i)}</li>"
                         for body in hand_sources
                         for i in md_list_items(body))
        sources_block = ('  <section class="sources">\n    <h2>Sources</h2>\n'
                         f'    <ul>\n{rows}\n    </ul>\n  </section>\n')

    html_out = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(head_title(f"{disp}, {city_name}"))}</title>
  <meta name="description" content="{esca(desc)}">
  <link rel="canonical" href="{SITE}{path}">
{ICON_LINKS}
{CSS_LINK}
{HUGEICONS_LINK}
  <script type="module" src="/shared/site.js"></script>
{ld_block(breadcrumb_ld([(city_name, f"/{ctx['city']}/"),
                         (area_name, f"/{ctx['city']}/{ctx['area']}/"),
                         (disp, None)]))}
{ld_block(collection_ld(path, disp, desc,
                        [(title, f"{path}{href}/")
                         for _n, href, title, *_rest in entries]))}
</head>
<body>
<header class="site-header">
  <a class="wordmark" href="/">Know This Place</a>
  <nav class="breadcrumb" aria-label="Breadcrumb">
    <a href="/{ctx['city']}/">{esc(city_name)}</a>{CRUMB_SEP}
    <a href="/{ctx['city']}/{ctx['area']}/">{esc(area_name)}</a>{CRUMB_SEP}
    <span aria-current="page">{esc(disp)}</span>
  </nav>
</header>

<main>
  <h1>{esc(disp)}</h1>
  <p class="lead">{esc(lead)}</p>

  <div class="stats">
{stat_html}
  </div>

{cols_open}{hand_html}      <div class="section-head"><i class="hgi-stroke hgi-city-03"></i><h2>Buildings</h2></div>
      <ul class="place-list">
{list_html}
      </ul>
{cols_close}{nearby}</main>

<footer class="site-footer">
{sources_block}  <p class="feedback-cta">
    Live on {esc(disp)}, or know a building we should cover next?
    <a href="{feedback_url(disp, path)}">Tell us.</a>
  </p>
  <p class="colophon">Know This Place is an
  <a href="{REPO}">open source</a> project by <a href="https://stanfordrosenthal.com">Stanford Rosenthal</a>.</p>
  <p class="land-ack">Created with care in Yelamu, also known as San Francisco, on the unceded, traditional Tribal lands of the Ramaytush &amp; Muwekma Ohlone people.</p>
</footer>
</body>
</html>
"""
    (street_dir / "index.html").write_text(html_out, encoding="utf-8")
    return True


NEIGHBORHOOD_SECTION = "Streets documented so far"
PLACES_SECTION = "Parks and public spaces"


def area_places(area_dir: Path) -> list:
    """(slug, name, hook) for every place page filed under a neighborhood."""
    out = []
    for d in sorted(area_dir.iterdir()):
        if d.is_dir() and is_place_dir(d):
            rec = json.loads((d / PLACE_FILE).read_text(encoding="utf-8"))
            out.append((d.name, rec["name"], place_hook(rec)))
    return sorted(out, key=lambda x: x[1].lower())


def existing_street_hooks(area_dir: Path) -> dict:
    """slug -> the hook a neighborhood hub already shows for that street.

    A street's line on the neighborhood hub is generated ("3 buildings, built
    1901–1986"), but a person will often have replaced it with something worth
    reading ("The Crocker Bank Building of 1908, and two buildings on the block
    where Samuel Brannan built in 1853"). Rebuilding the list to add one street
    must not throw the rest of them away — this is the same courtesy `hub_lead`
    pays a street hub's own intro paragraph.

    index.md is the source of truth for a hub page's hand-written content —
    index.html is a rendering of it, never edited independently (see
    AGENTS.md's "Hub pages" note and `scripts/validate.py`'s
    `check_hub_sync`, which fails the build if the two disagree). So only
    index.md is read here.
    """
    md = area_dir / "index.md"
    if not md.exists():
        return {}
    return {m.group(1): m.group(2).strip() for m in re.finditer(
        r"^- \[[^\]]+\]\(([^/)]+)/\)\s+—\s+(.+)$", md.read_text(encoding="utf-8"),
        re.M)}


def street_summary(street_dir: Path, kept: dict = None) -> tuple:
    """(display name, count, hook) for one street, read off its pages."""
    recs = [json.loads((d / "data.json").read_text())
            for d in sorted(street_dir.iterdir(), key=lambda x: num_key(x.name))
            if d.is_dir() and (d / "data.json").exists()]
    if not recs:
        return None
    disp = street_display_name(recs)
    years = sorted(r["parcel"]["year_built"] for r in recs
                   if r.get("parcel", {}).get("year_built"))
    hook = f"{len(recs):,} building{'' if len(recs) == 1 else 's'}"
    if years:
        hook += (f", built {years[0]}–{years[-1]}" if years[0] != years[-1]
                 else f", built {years[0]}")
    districts = collections.Counter(district_of(r)["name"]
                                    for r in recs if district_of(r).get("name"))
    if districts:
        name, count = districts.most_common(1)[0]
        hook += f"; {count:,} in the {name}"
    return disp, len(recs), (kept or {}).get(street_dir.name) or hook + "."


def write_neighborhood_hub(area_dir: Path, ctx: dict) -> int:
    """Rewrite only the street list on a neighborhood hub.

    The rest of the page — the lead, the naming explanation, the closing note —
    is a human's prose and is left exactly as it is, and so is any hook a person
    has written for a street already on the list.
    """
    kept = existing_street_hooks(area_dir)
    streets = []
    for street_dir in sorted(area_dir.iterdir()):
        if not street_dir.is_dir():
            continue
        summary = street_summary(street_dir, kept)
        if summary:
            streets.append((street_dir.name, *summary))
    if not streets:
        return 0
    streets.sort(key=lambda s: s[1])
    places = area_places(area_dir)

    md_path, html_path = area_dir / "index.md", area_dir / "index.html"
    if md_path.exists():
        text = md_path.read_text(encoding="utf-8")
        block = "\n".join(f"- [{disp}]({slug}/) — {hook}"
                          for slug, disp, _n, hook in streets)
        # A list item may wrap onto indented continuation lines — consume those
        # too, or the tail of the old entry survives the replacement.
        new, n = re.subn(
            rf"(## {re.escape(NEIGHBORHOOD_SECTION)}\n\n)"
            rf"(?:- .*\n(?:[ \t]+\S.*\n)*)+",
            lambda m: m.group(1) + block + "\n", text)
        if not n:
            raise SystemExit(f"{md_path}: no '## {NEIGHBORHOOD_SECTION}' list to replace")
        new = md_places_section(new, places)
        md_path.write_text(new, encoding="utf-8")

    if html_path.exists():
        text = html_path.read_text(encoding="utf-8")
        # A committed hub carries the unhashed link (see CSS_SOURCE_LINK), and
        # this puts back one that a hand edit or an old branch hashed.
        text, n_link = re.subn(
            r'[ \t]*<link rel="stylesheet" href="/shared/site\.css[^"]*">',
            CSS_SOURCE_LINK, text)
        if not n_link:
            raise SystemExit(f"{html_path}: no stylesheet link to update")
        block = "\n".join(
            f'    <li><a href="{slug}/">{esc(disp)}</a><br>\n'
            f'      <span class="hook">{esc(hook)}</span></li>'
            for slug, disp, _n, hook in streets)
        new, n = re.subn(
            rf"(<h2>{re.escape(NEIGHBORHOOD_SECTION)}</h2></div>\s*"
            rf'<ul class="place-list">\n)(.*?)(\n  </ul>)',
            lambda m: m.group(1) + block + m.group(3), text, flags=re.S)
        if not n:
            raise SystemExit(f"{html_path}: no '{NEIGHBORHOOD_SECTION}' list to replace")
        new = html_places_section(new, places)
        html_path.write_text(neighborhood_ld(
            new, area_dir, streets + [(slug, name, 0, hook) for slug, name, hook in places]),
            encoding="utf-8")
    return len(streets)


def md_places_section(text: str, places: list) -> str:
    """Replace a hub's place list in `index.md`, or add it after the streets.

    Generated wholesale from the place pages, like the street list above it,
    and in the same `- [name](slug/) — hook` shape, so `validate.check_hub_sync`
    holds the two files to the same list.
    """
    block = "\n".join(f"- [{name}]({slug}/) — {hook}" for slug, name, hook in places)
    head = f"## {PLACES_SECTION}\n\n"
    if head in text:
        pat = rf"({re.escape(head)})(?:- .*\n(?:[ \t]+\S.*\n)*)+"
        if not places:
            return re.sub(rf"{re.escape(head)}(?:- .*\n(?:[ \t]+\S.*\n)*)+\n?", "", text)
        return re.sub(pat, lambda m: m.group(1) + block + "\n", text)
    if not places:
        return text
    return re.sub(
        rf"(## {re.escape(NEIGHBORHOOD_SECTION)}\n\n(?:- .*\n(?:[ \t]+\S.*\n)*)+)",
        lambda m: m.group(1) + "\n" + head + block + "\n", text, count=1)


def html_places_section(text: str, places: list) -> str:
    """The same list in `index.html`: replaced where it is, added where not."""
    items = "\n".join(
        f'    <li><a href="{slug}/">{esc(name)}</a><br>\n'
        f'      <span class="hook">{esc(hook)}</span></li>'
        for slug, name, hook in places)
    head = f"<h2>{PLACES_SECTION}</h2></div>"
    if head in text:
        return re.sub(
            rf"({re.escape(head)}\s*<ul class=\"place-list\">\n)(.*?)(\n  </ul>)",
            lambda m: m.group(1) + items + m.group(3), text, count=1, flags=re.S)
    if not places:
        return text
    section = (f'\n\n  <div class="section-head"><span class="ic ic-lot"></span>'
               f'{head}\n  <ul class="place-list">\n{items}\n  </ul>')
    return re.sub(
        rf"(<h2>{re.escape(NEIGHBORHOOD_SECTION)}</h2></div>\s*"
        rf'<ul class="place-list">\n.*?\n  </ul>)',
        lambda m: m.group(1) + section, text, count=1, flags=re.S)


# Everything from the shared enhancement script to the end of the head. A
# neighborhood hub is otherwise a human's prose that this file only patches, so
# its structured data is rewritten wholesale in the one region no hand-written
# content occupies — replacing the region rather than inserting into it is what
# makes a second `hubs` run leave the page alone.
HUB_HEAD_LD = re.compile(
    r'(<script type="module" src="/shared/site\.js"></script>)'
    r'.*?(\n</head>)', re.S)


def neighborhood_ld(text: str, area_dir: Path, streets: list) -> str:
    """Put the hub's `BreadcrumbList` and `ItemList` in its `<head>`."""
    city_slug, area_slug = area_dir.parent.name, area_dir.name
    path = f"/{city_slug}/{area_slug}/"
    city_name = " ".join(w.capitalize() for w in city_slug.split("-"))
    disp = area_display(path)
    m = re.search(r'<meta name="description" content="([^"]*)"', text)
    desc = html.unescape(m.group(1)) if m else disp
    blocks = "\n".join(ld_block(obj) for obj in (
        breadcrumb_ld([(city_name, f"/{city_slug}/"), (disp, None)]),
        collection_ld(path, disp, desc,
                      [(street_disp, f"{path}{slug}/")
                       for slug, street_disp, _n, _hook in streets])))
    out, n = HUB_HEAD_LD.subn(lambda m: f"{m.group(1)}\n{blocks}{m.group(2)}", text)
    if not n:
        raise SystemExit(f"{area_dir / 'index.html'}: no <head> to put "
                         f"structured data in")
    return out


# --------------------------------------------------------------------------
# Neighborhood overviews: photo, boundary map, named buildings
# --------------------------------------------------------------------------
# A neighborhood hub opens with three generated blocks between its lead and
# its first section: the neighborhood's photo, a map of its official boundary
# with a dot for every documented page inside it, and the named buildings and
# city landmarks inside it, each with its facade. All three are projections of
# other files — the photo's credit and the boundary are in the hub's own
# `hub.json`, the dots and the names in the pages' `data.json` and
# `place.json` — so `overviews` rewrites the region wholesale on every build,
# between two comments that mark it, and nothing in it is ever hand-edited.
#
# The map is the boundary and the dots, drawn as inline SVG, so it is whole
# with no JS: a reader without the script still sees the shape and where the
# documented buildings sit in it. <ktp-areamap> slides a Mapbox basemap under
# it, fetched for the exact centre and zoom the SVG was projected at.
#
# Membership is by the boundary, not the directory. A page is filed under the
# neighborhood its street was seeded in, and the city's lines don't follow
# that (a Pacific Heights house on a Marina street), so the map of a boundary shows what is inside it,
# wherever the page is filed.

# The official line each neighborhood directory is drawn from: the city's
# Analysis Neighborhoods where a directory is one, else the polygon of the
# same name in SF Find Neighborhoods, else (the East Cut) the community
# benefit district the name belongs to. A directory with no polygon in any
# city dataset would get a map of its own pages, with no outline.
DS_ANALYSIS_NEIGHBORHOODS = "j2bu-swwd"
DS_FIND_NEIGHBORHOODS = "gfpk-269f"
DS_CBDS = "c28a-f6gs"
BOUNDARY_DATASETS = {
    DS_ANALYSIS_NEIGHBORHOODS: ("Analysis Neighborhoods", "nhood", "the_geom"),
    DS_FIND_NEIGHBORHOODS: ("SF Find Neighborhoods", "name", "the_geom"),
    DS_CBDS: ("Community Benefit Districts", "community_benefit_district", "multipolygon"),
}
BOUNDARY_SOURCE = {
    "bayview-hunters-point": (DS_ANALYSIS_NEIGHBORHOODS, "Bayview Hunters Point"),
    "bernal-heights": (DS_ANALYSIS_NEIGHBORHOODS, "Bernal Heights"),
    "castro": (DS_ANALYSIS_NEIGHBORHOODS, "Castro/Upper Market"),
    "chinatown": (DS_ANALYSIS_NEIGHBORHOODS, "Chinatown"),
    "dogpatch": (DS_FIND_NEIGHBORHOODS, "Dogpatch"),
    "east-cut": (DS_CBDS, "East Cut (Greater Rincon Hill)"),
    "excelsior": (DS_ANALYSIS_NEIGHBORHOODS, "Excelsior"),
    "financial-district": (DS_FIND_NEIGHBORHOODS, "Financial District"),
    "glen-park": (DS_ANALYSIS_NEIGHBORHOODS, "Glen Park"),
    "golden-gate-park": (DS_ANALYSIS_NEIGHBORHOODS, "Golden Gate Park"),
    "haight-ashbury": (DS_ANALYSIS_NEIGHBORHOODS, "Haight Ashbury"),
    "hayes-valley": (DS_ANALYSIS_NEIGHBORHOODS, "Hayes Valley"),
    "ingleside-terraces": (DS_FIND_NEIGHBORHOODS, "Ingleside Terraces"),
    "inner-richmond": (DS_ANALYSIS_NEIGHBORHOODS, "Inner Richmond"),
    "inner-sunset": (DS_ANALYSIS_NEIGHBORHOODS, "Inner Sunset"),
    "japantown": (DS_ANALYSIS_NEIGHBORHOODS, "Japantown"),
    "lakeshore": (DS_ANALYSIS_NEIGHBORHOODS, "Lakeshore"),
    "lone-mountain": (DS_ANALYSIS_NEIGHBORHOODS, "Lone Mountain/USF"),
    "marina": (DS_ANALYSIS_NEIGHBORHOODS, "Marina"),
    "mission": (DS_ANALYSIS_NEIGHBORHOODS, "Mission"),
    "mission-bay": (DS_ANALYSIS_NEIGHBORHOODS, "Mission Bay"),
    "nob-hill": (DS_ANALYSIS_NEIGHBORHOODS, "Nob Hill"),
    "noe-valley": (DS_ANALYSIS_NEIGHBORHOODS, "Noe Valley"),
    "north-beach": (DS_ANALYSIS_NEIGHBORHOODS, "North Beach"),
    "oceanview-merced-ingleside": (DS_ANALYSIS_NEIGHBORHOODS, "Oceanview/Merced/Ingleside"),
    "outer-mission": (DS_ANALYSIS_NEIGHBORHOODS, "Outer Mission"),
    "outer-richmond": (DS_ANALYSIS_NEIGHBORHOODS, "Outer Richmond"),
    "pacific-heights": (DS_ANALYSIS_NEIGHBORHOODS, "Pacific Heights"),
    "portola": (DS_ANALYSIS_NEIGHBORHOODS, "Portola"),
    "potrero-hill": (DS_ANALYSIS_NEIGHBORHOODS, "Potrero Hill"),
    "presidio-heights": (DS_ANALYSIS_NEIGHBORHOODS, "Presidio Heights"),
    "russian-hill": (DS_ANALYSIS_NEIGHBORHOODS, "Russian Hill"),
    "seacliff": (DS_ANALYSIS_NEIGHBORHOODS, "Seacliff"),
    "south-beach": (DS_FIND_NEIGHBORHOODS, "South Beach"),
    "south-of-market": (DS_ANALYSIS_NEIGHBORHOODS, "South of Market"),
    "sunset-parkside": (DS_ANALYSIS_NEIGHBORHOODS, "Sunset/Parkside"),
    "tenderloin": (DS_ANALYSIS_NEIGHBORHOODS, "Tenderloin"),
    "treasure-island": (DS_ANALYSIS_NEIGHBORHOODS, "Treasure Island"),
    "twin-peaks": (DS_ANALYSIS_NEIGHBORHOODS, "Twin Peaks"),
    "union-square": (DS_FIND_NEIGHBORHOODS, "Downtown / Union Square"),
    "visitacion-valley": (DS_ANALYSIS_NEIGHBORHOODS, "Visitacion Valley"),
    "west-of-twin-peaks": (DS_ANALYSIS_NEIGHBORHOODS, "West of Twin Peaks"),
    "western-addition": (DS_ANALYSIS_NEIGHBORHOODS, "Western Addition"),
}

# Douglas–Peucker tolerance for a stored outline, in degrees: about 3 m, under
# a pixel at the zoom a whole neighborhood is drawn at, and it takes the
# city's polygons from thousands of vertices to a few hundred.
BOUNDARY_TOLERANCE = 0.00003

OVERVIEW_START = "<!-- overview: added by build_site.py --stage / --serve; never committed -->"
OVERVIEW_END = "<!-- /overview -->"

# The map's frame, in the Mapbox Static Images API's logical pixels. 1280 is
# the API's widest; the height follows the boundary's own proportions within
# these bounds, so a long neighborhood isn't drawn as a sliver.
AREA_MAP_W = 1280
AREA_MAP_H = (640, 1024)
AREA_MAP_PAD = 0.06          # of the frame, on every side
AREA_MAP_MAX_ZOOM = 17.0
# Named buildings shown as cards with their facade; the rest are listed.
SHOWCASE_CARDS = 12


def _dp(points: list, tol: float) -> list:
    """Douglas–Peucker on one ring, endpoints kept."""
    if len(points) < 3:
        return points
    keep = [False] * len(points)
    keep[0] = keep[-1] = True
    stack = [(0, len(points) - 1)]
    while stack:
        a, b = stack.pop()
        (x1, y1), (x2, y2) = points[a], points[b]
        dx, dy = x2 - x1, y2 - y1
        norm = math.hypot(dx, dy)
        far, far_d = None, tol
        for i in range(a + 1, b):
            x0, y0 = points[i]
            d = (abs(dy * x0 - dx * y0 + x2 * y1 - y2 * x1) / norm if norm
                 else math.hypot(x0 - x1, y0 - y1))
            if d > far_d:
                far, far_d = i, d
        if far is not None:
            keep[far] = True
            stack += [(a, far), (far, b)]
    return [p for p, k in zip(points, keep) if k]


def simplify_multipolygon(coords: list, tol: float = BOUNDARY_TOLERANCE) -> list:
    out = []
    for poly in coords:
        rings = []
        for ring in poly:
            r = _dp([(round(x, 6), round(y, 6)) for x, y, *_ in ring], tol)
            if len(r) >= 4:
                rings.append([[round(x, 5), round(y, 5)] for x, y in r])
        if rings:
            out.append(rings)
    return out


def in_multipolygon(lng: float, lat: float, coords: list) -> bool:
    return any(_in_ring(lng, lat, poly[0])
               and not any(_in_ring(lng, lat, hole) for hole in poly[1:])
               for poly in coords)


def read_hub_json(area_dir: Path) -> dict:
    path = area_dir / "hub.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def write_hub_json(area_dir: Path, data: dict) -> None:
    (area_dir / "hub.json").write_text(
        json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def cmd_boundaries(args) -> int:
    """Fetch each neighborhood's official boundary into its `hub.json`."""
    retrieved = args.retrieved or date.today().isoformat()
    areas = args.area or sorted(BOUNDARY_SOURCE)
    for area in areas:
        if area not in BOUNDARY_SOURCE:
            raise SystemExit(f"{area}: no official boundary named in BOUNDARY_SOURCE")
        dataset, value = BOUNDARY_SOURCE[area]
        label, field, geom = BOUNDARY_DATASETS[dataset]
        rows = api_get(dataset, {"$select": geom, "$where": f"{field}='{value}'"})
        if len(rows) != 1 or not rows[0].get(geom):
            raise SystemExit(f"{area}: expected one {label} polygon named {value!r}, "
                             f"got {len(rows)}")
        g = rows[0][geom]
        coords = simplify_multipolygon(
            g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]])
        area_dir = ROOT / args.city / area
        hub = read_hub_json(area_dir)
        hub["boundary"] = {
            "name": value,
            "dataset": label,
            "dataset_id": dataset,
            "url": f"https://data.sf.gov/d/{dataset}",
            "query": (f"https://data.sf.gov/resource/{dataset}.geojson?"
                      + urllib.parse.urlencode({field: value})),
            "retrieved": retrieved,
            "coordinates": coords,
        }
        write_hub_json(area_dir, hub)
        print(f"  {area}: {label} '{value}', "
              f"{sum(len(r) for p in coords for r in p)} vertices")
    return 0


def _merc(lng: float, lat: float) -> tuple[float, float]:
    """Web Mercator, as a fraction of the world's width (0–1 on both axes)."""
    s = math.sin(math.radians(lat))
    return (lng + 180) / 360, 0.5 - math.log((1 + s) / (1 - s)) / (4 * math.pi)


def _unmerc(x: float, y: float) -> tuple[float, float]:
    lat = math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y))))
    return x * 360 - 180, lat


def area_frame(points: list) -> dict:
    """The centre, zoom and size of a static map that frames `points`.

    Mapbox's static images are drawn on 512-pixel tiles, so at zoom z the
    world is 512·2^z logical pixels wide; the SVG is projected on the same
    terms, which is what lets the basemap sit exactly under it.
    """
    ms = [_merc(lng, lat) for lng, lat in points]
    xs, ys = [m[0] for m in ms], [m[1] for m in ms]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    dx, dy = max(x1 - x0, 1e-9), max(y1 - y0, 1e-9)
    w = AREA_MAP_W
    h = round(min(max(w * dy / dx, AREA_MAP_H[0]), AREA_MAP_H[1]) / 16) * 16
    usable = 1 - 2 * AREA_MAP_PAD
    zoom = math.log2(min(w * usable / (dx * 512), h * usable / (dy * 512)))
    zoom = min(math.floor(zoom * 100) / 100, AREA_MAP_MAX_ZOOM)
    lng, lat = _unmerc((x0 + x1) / 2, (y0 + y1) / 2)
    lng, lat = round(lng, 6), round(lat, 6)
    return {"lng": lng, "lat": lat, "zoom": zoom, "w": w, "h": h}


def _projector(frame: dict):
    cx, cy = _merc(frame["lng"], frame["lat"])
    scale = 512 * 2 ** frame["zoom"]

    def project(lng: float, lat: float) -> tuple[float, float]:
        x, y = _merc(lng, lat)
        return (frame["w"] / 2 + (x - cx) * scale, frame["h"] / 2 + (y - cy) * scale)
    return project


def _num(v: float) -> str:
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _dots_path(points: list, project, frame: dict) -> str:
    """Every point as a zero-length segment: a round cap draws it as a dot, so
    a few thousand markers are one path, and a 1-unit grid folds together the
    ones that would land on top of each other anyway."""
    seen, out = set(), []
    for lng, lat in points:
        x, y = project(lng, lat)
        key = (round(x), round(y))
        if key in seen or not (0 <= x <= frame["w"] and 0 <= y <= frame["h"]):
            continue
        seen.add(key)
        out.append(f"M{key[0]} {key[1]}h0")
    return "".join(out)


def _outline_path(coords: list, project) -> str:
    parts = []
    for poly in coords:
        for ring in poly:
            pts = [project(x, y) for x, y in ring]
            parts.append("M" + "L".join(f"{_num(x)} {_num(y)}" for x, y in pts) + "Z")
    return "".join(parts)


@functools.lru_cache(maxsize=1)
def overview_pages(city_slug: str) -> tuple:
    """Every page with coordinates, read once for all the hubs: address pages
    as (lng, lat, path, rec) and place pages as (lng, lat, path, None)."""
    city_dir = ROOT / city_slug
    out = []
    for data_path in sorted(city_dir.glob("*/*/*/data.json")):
        rec = json.loads(data_path.read_text(encoding="utf-8"))
        c = rec.get("coordinates") or {}
        if isinstance(c.get("lat"), (int, float)) and isinstance(c.get("lng"), (int, float)):
            path = rec.get("path") or "/" + data_path.parent.relative_to(ROOT).as_posix() + "/"
            out.append((c["lng"], c["lat"], path, rec))
    for place_path in sorted(city_dir.glob("*/*/place.json")):
        rec = json.loads(place_path.read_text(encoding="utf-8"))
        c = rec.get("coordinates") or {}
        if isinstance(c.get("lat"), (int, float)) and isinstance(c.get("lng"), (int, float)):
            path = rec.get("path") or "/" + place_path.parent.relative_to(ROOT).as_posix() + "/"
            out.append((c["lng"], c["lat"], path, None))
    return tuple(out)


def hub_photo_credit_html(photo: dict) -> str:
    """The credit a photo's license asks for: title, author, license, source,
    and that this copy was cropped. Pexels and Unsplash ask for none, and get
    the same line anyway."""
    title = tidy_credit(re.sub(r"\.(jpe?g|png|tiff?)$", "", photo["title"], flags=re.I))
    parts = [f'<a href="{esca(photo["source_url"])}">{esc(title)}</a>']
    if photo.get("author"):
        parts.append(f"by {esc(tidy_credit(photo['author']))}")
    lic = (f'<a href="{esca(photo["license_url"])}">{esc(photo["license"])}</a>'
           if photo.get("license_url") else esc(photo["license"]))
    via = f", via {esc(photo['source'])}" if photo.get("source") else ""
    edit = f"; {esc(photo['modified'])}" if photo.get("modified") else ""
    return f"Photo: {' '.join(parts)}, {lic}{via}{edit}."


def showcase_entries(recs: list) -> list:
    """The named buildings in a boundary: those with a photograph of their
    own first, so the cards a hub leads with show the building rather than
    Street View, then within each group city landmarks first, by number, and
    the rest oldest first."""
    named = []
    for lng, lat, path, rec in recs:
        name = building_name(rec)
        if not name:
            continue
        cl = rec.get("city_landmark") or {}
        num = cl.get("number") if cl.get("name") else None
        year = (rec.get("parcel") or {}).get("year_built")
        year = int(year) if str(year or "").isdigit() and int(year) > 0 else None
        named.append({"lng": lng, "lat": lat, "path": path, "rec": rec, "name": name,
                      "landmark": num if isinstance(num, int) else (0 if cl.get("name") else None),
                      "year": year,
                      "photo": page_photo(dict(rec, path=path)) is not None})
    named.sort(key=lambda e: (not e["photo"], e["landmark"] is None, e["landmark"] or 0,
                              e["year"] is None, e["year"] or 0, e["name"]))
    return named


def overview_html(area_dir: Path, hub: dict, heading: str, static_map: bool = True) -> str:
    # `static_map` False is a hub that gets the homepage's live map laid over
    # it (map_into): the SVG "Map" section would repeat it, and the numbers on
    # the named buildings only key that section's marks, so both go.

    city_slug = area_dir.parent.name
    pages = overview_pages(city_slug)
    boundary = hub.get("boundary")
    prefix = f"/{city_slug}/{area_dir.name}/"
    if boundary:
        coords = boundary["coordinates"]
        lo_x = min(p[0] for poly in coords for p in poly[0])
        hi_x = max(p[0] for poly in coords for p in poly[0])
        lo_y = min(p[1] for poly in coords for p in poly[0])
        hi_y = max(p[1] for poly in coords for p in poly[0])
        inside = [p for p in pages if lo_x <= p[0] <= hi_x and lo_y <= p[1] <= hi_y
                  and in_multipolygon(p[0], p[1], coords)]
        frame_pts = [(x, y) for poly in coords for x, y in poly[0]]
    else:
        inside = [p for p in pages if p[2].startswith(prefix)]
        frame_pts = [(p[0], p[1]) for p in inside]
    out = []

    photo = hub.get("photo")
    if photo and (area_dir / photo["file"]).exists():
        out.append(
            f'  <figure class="hub-photo">\n'
            f'    <img src="{esca(photo["file"])}" width="{photo["width"]}" '
            f'height="{photo["height"]}" alt="{esca(photo.get("alt") or photo["title"])}">\n'
            # The site's own photos (`"own": true`, Stan's) carry no credit line.
            + ("" if photo.get("own") else
               f'    <figcaption class="photo-credit">{hub_photo_credit_html(photo)}</figcaption>\n')
            + f'  </figure>')

    addresses = [p for p in inside if p[3] is not None]
    places = [p for p in inside if p[3] is None]
    named = showcase_entries(addresses)
    cards, rest = named[:SHOWCASE_CARDS], named[SHOWCASE_CARDS:]

    if frame_pts and static_map:
        frame = area_frame(frame_pts)
        project = _projector(frame)
        w, h = frame["w"], frame["h"]
        svg = [f'<svg viewBox="0 0 {w} {h}" aria-hidden="true" focusable="false">']
        if boundary:
            outline = _outline_path(boundary["coordinates"], project)
            svg.append(f'<path class="area-mask" fill-rule="evenodd" '
                       f'd="M0 0H{w}V{h}H0Z{outline}"/>')
            svg.append(f'<path class="area-shape" d="{outline}"/>')
        for cls, group in (("area-dots", addresses), ("area-dots area-dots-place", places)):
            d = _dots_path([(p[0], p[1]) for p in group], project, frame)
            if d:
                svg.append(f'<path class="{cls}" d="{d}"/>')
        svg.append("</svg>")
        marks = []
        for i, e in enumerate(cards, 1):
            x, y = project(e["lng"], e["lat"])
            marks.append(
                f'      <a class="area-mark" href="{esca(e["path"])}" '
                f'style="--x:{x / w * 100:.2f};--y:{y / h * 100:.2f}" '
                f'aria-label="{i}. {esca(e["name"])}">{i}</a>')
        n_addr, n_place = len(addresses), len(places)
        counts = [f'<span class="legend-item"><span class="swatch swatch-warm"></span>'
                  f'{n_addr:,} documented {"building" if n_addr == 1 else "buildings"}</span>']
        if n_place:
            counts.append(f'<span class="legend-item"><span class="swatch swatch-cool"></span>'
                          f'{n_place:,} {"park or public space" if n_place == 1 else "parks and public spaces"}</span>')
        if boundary:
            src = (f'Boundary: <a href="{esca(boundary["url"])}">{esc(boundary["dataset"])}</a> '
                   f'({esc(boundary["name"])}), DataSF, retrieved {esc(boundary["retrieved"])}.')
        else:
            src = "No city dataset draws this neighborhood’s boundary; the dots are its documented pages."
        label = f"Map of {heading}"
        out.append(
            f'  <div class="section-head"><span class="ic ic-pin"></span><h2>Map</h2></div>\n'
            f'  <ktp-areamap center="{frame["lng"]},{frame["lat"]}" zoom="{frame["zoom"]}" '
            f'size="{w}x{h}" label="{esca(label)}">\n'
            f'    <figure class="area-map">\n'
            f'      <div class="area-map-frame">\n'
            f'      {"".join(svg)}\n'
            + ("\n".join(marks) + "\n" if marks else "")
            + f'      </div>\n'
            f'      <figcaption><span class="legend">{"".join(counts)}</span>'
            f'<span class="area-map-source">{src}</span></figcaption>\n'
            f'    </figure>\n'
            f'  </ktp-areamap>')

    if named:
        items = []
        for i, e in enumerate(cards, 1):
            rec = e["rec"]
            bits = [page_title(rec)]
            if e["landmark"]:
                bits.append(f"City landmark #{e['landmark']}")
            elif e["landmark"] == 0:
                bits.append("City landmark")
            items.append(
                f'    <li>\n'
                f'      <a href="{esca(e["path"])}">\n'
                + (f'        <span class="showcase-num">{i}</span>\n' if static_map else '')
                + f'{facade_media(rec, e["name"], cls="media", indent="        ", caption=False)}\n'
                f'        <span class="showcase-name">{esc(e["name"])}</span>\n'
                f'        <span class="showcase-sub">{esc(" · ".join(bits))}</span>\n'
                f'      </a>\n'
                f'    </li>')
        block = (f'  <div class="section-head"><span class="ic ic-layers"></span>'
                 f'<h2>Named buildings and landmarks</h2></div>\n'
                 f'  <ol class="showcase">\n' + "\n".join(items) + "\n  </ol>")
        if rest:
            links = ", ".join(f'<a href="{esca(e["path"])}">{esc(e["name"])}</a>' for e in rest)
            block += f'\n  <p class="showcase-more">Also here: {links}.</p>'
        out.append(block)

    return (f"  {OVERVIEW_START}\n" + "\n\n".join(out) + f"\n  {OVERVIEW_END}") if out else ""


def overview_into(text: str, area_dir: Path) -> str:
    """`text`, a neighborhood hub's HTML, with its overview region in place.

    The overview is never committed. It shows every named building inside the
    boundary with its photo, so any page's new photo, name or year changes it,
    and a committed copy would go stale on every branch that touches a page
    (#652: a Know This Photo PR failed `validate` on the South Beach hub). It
    is put in where the page leaves the tree instead: `build_site.py --stage`
    for the deploy and the previews, and `--serve` for a look on a laptop.
    """
    m = re.search(r"<h1>(.*?)</h1>", text, re.S)
    heading = html.unescape(m.group(1)) if m else area_dir.name
    block = overview_html(area_dir, read_hub_json(area_dir), heading,
                          static_map=live_map_slug(area_dir) is None)
    region = re.compile(rf"\n*[ \t]*{re.escape(OVERVIEW_START)}.*?{re.escape(OVERVIEW_END)}",
                        re.S)
    if region.search(text):
        return region.sub(lambda _: "\n\n" + block if block else "", text, count=1)
    if not block:
        return text
    for anchor in (r'<p class="lead">.*?</p>', r"<h1>.*?</h1>"):
        new, n = re.subn(f"({anchor})", lambda m: m.group(1) + "\n\n" + block,
                         text, count=1, flags=re.S)
        if n:
            return new
    raise SystemExit(f"{area_dir / 'index.html'}: no lead or <h1> to put the overview after")


MAP_HEAD = ("<!-- map head:", "<!-- /map head -->")
MAP_SHELL = ("<!-- map shell:", "<!-- /map shell -->")


@functools.lru_cache(maxsize=1)
def _map_parts() -> tuple[dict, str, str]:
    """The homepage map's head and shell, and hub URL → Analysis Neighborhood."""
    home = (ROOT / "index.html").read_text(encoding="utf-8")

    def region(marks):
        i = home.index(marks[0])
        i = home.rindex("\n", 0, i) + 1
        j = home.index(marks[1]) + len(marks[1])
        return home[i:j] + "\n"
    try:
        index = json.loads((MAP_DIR / "index.json").read_text(encoding="utf-8"))
    except FileNotFoundError:
        index = []
    by_hub = {a["hub"]: a["slug"] for a in index if a.get("hub")}
    return by_hub, region(MAP_HEAD), region(MAP_SHELL)


def live_map_slug(area_dir: Path) -> str | None:
    """The Analysis Neighborhood a hub is on the homepage map as, if any."""
    rel = area_dir.resolve().relative_to(ROOT)
    return _map_parts()[0].get(f"/{rel.as_posix()}/")


def map_into(text: str, area_dir: Path) -> str:
    """`text`, a neighborhood hub's HTML, with the homepage map laid over it.

    Picking a neighborhood on the homepage map swaps its hub in below the map
    and takes the hub's URL, so the hub itself has to open the same way: on
    the map, zoomed to its neighborhood, with the hub below. Like the
    overview, it is put in on the way out (`build_site.py --stage` and
    `--serve`) and never committed: the hub stays a static page whose content
    is all in its HTML, and the map is an enhancement on top of it. Only a
    hub that is one of the city's Analysis Neighborhoods has a place on the
    map; any other hub is returned untouched.
    """
    _, head, shell = _map_parts()
    slug = live_map_slug(area_dir)
    if not slug or MAP_SHELL[0] in text:
        return text
    m = re.search(r"<h1>(.*?)</h1>", text, re.S)
    label = m.group(1).strip() if m else area_dir.name
    shell = shell.replace('<div class="map-shell">',
                          f'<div class="map-shell" data-area="{esca(slug)}">', 1)
    shell = re.sub(r'(<a class="map-cue"[^>]*>).*?(<span)', lambda x: x.group(1) + label + x.group(2),
                   shell, count=1, flags=re.S)
    shell = shell.replace('<a class="map-brand" href="/">Know This Place</a>',
                          f'<a class="map-brand" href="/">{label}</a>', 1)
    text = text.replace("</head>", head + "</head>", 1)
    text = text.replace("<body>\n", "<body>\n" + shell, 1)
    return text.replace("<main>", '<main id="below">', 1)


def home_into(text: str) -> str:
    """`text`, the homepage, with the San Francisco hub's <main> below its map.

    The homepage is the map at the city's scale, so what sits under it is the
    city's hub, as a neighborhood's hub sits under the map zoomed to it. It is
    copied in on the way out rather than committed, so it is never a second
    copy to keep in step: the hub's links resolved against its own URL, and
    its static city map dropped, since the live one is right above it.
    """
    from urllib.parse import urljoin
    hub = (ROOT / "san-francisco" / "index.html").read_text(encoding="utf-8")
    m = re.search(r"<main>\n(.*?)</main>", hub, re.S)
    if not m:
        return text
    inner = re.sub(rf"\n*[ \t]*{re.escape(CITY_MAP_START)}.*?{re.escape(CITY_MAP_END)}",
                   "", m.group(1), count=1, flags=re.S)

    def resolve(x):
        url = x.group(2)
        if re.match(r"[a-z][a-z0-9+.-]*:|/|#", url):
            return x.group(0)
        return f'{x.group(1)}="{urljoin("/san-francisco/", url)}"'
    inner = re.sub(r'\b(href|src)="([^"]*)"', resolve, inner)
    return re.sub(r'(<main id="below">\n).*?(</main>)', lambda x: x.group(1) + inner + x.group(2),
                  text, count=1, flags=re.S)


def strip_overview(text: str) -> str:
    """`text` without its overview region: the shape a hub is committed in."""
    return re.sub(rf"\n*[ \t]*{re.escape(OVERVIEW_START)}.*?{re.escape(OVERVIEW_END)}",
                  "", text, count=1, flags=re.S)


def is_neighborhood_hub(page_dir: Path) -> bool:
    """A neighborhood hub's directory: `<city>/<area>/` with an index.html."""
    try:
        rel = page_dir.resolve().relative_to(ROOT)
    except ValueError:
        return False
    return (len(rel.parts) == 2 and rel.parts[1] != DISTRICTS_DIR
            and (ROOT / rel / "index.html").exists() and (ROOT / rel / "index.md").exists())


CITY_MAP_START = "<!-- city map: generated by seed_pages.py overviews; do not edit -->"
CITY_MAP_END = "<!-- /city map -->"


def _ring_area(ring: list) -> float:
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]))) / 2


def city_map_html(city_dir: Path) -> str:
    """The city page's map: every neighborhood hub's official boundary as one
    link to that hub, and nothing else on it.

    The same frame and projection as a hub's map, so <ktp-areamap> slides the
    same kind of basemap under it. The boundaries overlap where a directory is
    drawn from a finer dataset than its neighbours (Dogpatch inside Potrero
    Hill, the East Cut across South Beach), so the largest go down first and
    every smaller one stays on top, where it can still be clicked.
    """
    areas = []
    for d in sorted(city_dir.iterdir()):
        boundary = read_hub_json(d).get("boundary") if d.is_dir() else None
        if not boundary or not (d / "index.html").exists():
            continue
        m = re.search(r"<h1>(.*?)</h1>", (d / "index.html").read_text(encoding="utf-8"), re.S)
        name = html.unescape(m.group(1)).strip() if m else d.name
        size = sum(_ring_area(poly[0]) for poly in boundary["coordinates"])
        areas.append((size, d.name, name, boundary))
    if not areas:
        return ""
    areas.sort(key=lambda a: (-a[0], a[1]))
    frame = area_frame([(x, y) for _, _, _, b in areas
                        for poly in b["coordinates"] for x, y in poly[0]])
    project = _projector(frame)
    w, h = frame["w"], frame["h"]
    links = [f'<a href="{esca(slug)}/" aria-label="{esca(name)}"><title>{esc(name)}</title>'
             f'<path class="city-area" d="{_outline_path(b["coordinates"], project)}"/></a>'
             for _, slug, name, b in areas]
    datasets = {}
    for _, _, _, b in areas:
        datasets.setdefault(b["dataset"], b["url"])
    retrieved = max(b["retrieved"] for _, _, _, b in areas)
    named = [f'<a href="{esca(url)}">{esc(label)}</a>' for label, url in datasets.items()]
    listed = named[0] if len(named) == 1 else ", ".join(named[:-1]) + " and " + named[-1]
    missing = sorted(d.name for d in city_dir.iterdir()
                     if d.is_dir() and d.name != DISTRICTS_DIR and (d / "index.html").exists()
                     and d.name not in {a[1] for a in areas})
    gap = ""
    if missing:
        names = []
        for slug in missing:
            m = re.search(r"<h1>(.*?)</h1>",
                          (city_dir / slug / "index.html").read_text(encoding="utf-8"), re.S)
            names.append(html.unescape(m.group(1)).strip() if m else slug)
        gap = (f' {esc(" and ".join(names))} '
               f'{"is" if len(names) == 1 else "are"} in no city dataset, so {"it is" if len(names) == 1 else "they are"} not drawn.')
    return (f"  {CITY_MAP_START}\n"
            f'  <ktp-areamap center="{frame["lng"]},{frame["lat"]}" zoom="{frame["zoom"]}" '
            f'size="{w}x{h}" label="Map of San Francisco’s neighborhoods">\n'
            f'    <figure class="area-map city-map">\n'
            f'      <div class="area-map-frame">\n'
            f'      <svg viewBox="0 0 {w} {h}" role="group" '
            f'aria-label="Map of the neighborhoods documented so far">{"".join(links)}</svg>\n'
            f'      </div>\n'
            f'      <figcaption><span class="area-map-source">Boundaries: {listed}, DataSF, '
            f'retrieved {esc(retrieved)}.{gap}</span></figcaption>\n'
            f'    </figure>\n'
            f'  </ktp-areamap>\n'
            f"  {CITY_MAP_END}")


# The thumbnail the city page lists a neighborhood with, cut from its hub
# photo by `scripts/hub_thumbs.py` and committed beside it: 3:2, a 7.5rem tile
# at 2x. The build only reads it, so it stays stdlib.
HUB_THUMB = "assets/thumb.jpg"
HUB_THUMB_SIZE = (240, 160)
CITY_CREDITS_START = "<!-- neighborhood photo credits: generated by seed_pages.py city-map; do not edit -->"
CITY_CREDITS_END = "<!-- /neighborhood photo credits -->"
_THUMB_RE = re.compile(r'<a class="place-thumb"[^>]*><img [^>]*></a>'
                       r'|<span class="place-thumb place-thumb-empty"[^>]*><span class="ic ic-pin"></span></span>')


def city_list_thumbs(city_dir: Path, text: str) -> str:
    """`text`, the city page, with every neighborhood in its list led by a
    thumbnail of the hub's photo, and the photos' credits after the list.

    The list itself is hand-authored; this only puts a tile in front of each
    `<li><a href="slug/">`, and is idempotent, so it can be rerun as photos
    come and go. A hub with no photo, or no thumbnail cut from it yet, gets an
    empty tile, so the names stay in one column. The tile is a duplicate of
    the name's link, so it is hidden from assistive tech and the tab order.
    """
    m = re.search(r'(<ul class="place-list(?: place-list-thumbs)?">\n)(.*?)(\n[ \t]*</ul>)',
                  text, re.S)
    if not m:
        return text
    credits = []

    def tile(x):
        slug = x.group(2)
        hub_dir = city_dir / slug
        photo = read_hub_json(hub_dir).get("photo") if hub_dir.is_dir() else None
        if photo and (hub_dir / HUB_THUMB).exists() and (hub_dir / photo["file"]).exists():
            w, h = HUB_THUMB_SIZE
            img = (f'<a class="place-thumb" href="{esca(slug)}/" tabindex="-1" aria-hidden="true">'
                   f'<img src="{esca(slug)}/{HUB_THUMB}" width="{w}" height="{h}" alt="" '
                   f'loading="lazy" decoding="async"></a>')
            if not photo.get("own"):
                credits.append((x.group(3), photo))
        else:
            img = ('<span class="place-thumb place-thumb-empty" aria-hidden="true">'
                   '<span class="ic ic-pin"></span></span>')
        return x.group(1) + img + x.group(0)[len(x.group(1)):]

    body = _THUMB_RE.sub("", m.group(2))
    body = re.sub(r'(<li>)<a href="([^"/]+)/">(.*?)</a>', tile, body, flags=re.S)
    text = text[:m.start()] + '<ul class="place-list place-list-thumbs">\n' + body + text[m.end(2):]

    region = re.compile(rf"\n*[ \t]*{re.escape(CITY_CREDITS_START)}.*?{re.escape(CITY_CREDITS_END)}",
                        re.S)
    text = region.sub("", text, count=1)
    if credits:
        lines = "\n".join(f'      <li>{name}: {hub_photo_credit_html(photo).removeprefix("Photo: ")}</li>'
                          for name, photo in credits)
        block = (f"  {CITY_CREDITS_START}\n"
                 f'  <details class="photo-credits">\n'
                 f"    <summary>Photo credits</summary>\n"
                 f"    <ul>\n{lines}\n    </ul>\n"
                 f"  </details>\n"
                 f"  {CITY_CREDITS_END}")
        end = re.search(r'<ul class="place-list place-list-thumbs">\n.*?\n[ \t]*</ul>', text, re.S).end()
        text = text[:end] + "\n" + block + text[end:]
    return text


def write_city_map(city_dir: Path) -> bool:
    """Put the neighborhoods map on the city page, just above the list of
    neighborhoods it maps. The rest of that page is hand-authored."""
    html_path = city_dir / "index.html"
    if not html_path.exists():
        return False
    text = html_path.read_text(encoding="utf-8")
    block = city_map_html(city_dir)
    region = re.compile(rf"\n*[ \t]*{re.escape(CITY_MAP_START)}.*?{re.escape(CITY_MAP_END)}",
                        re.S)
    if region.search(text):
        new = region.sub(lambda _: "\n" + block if block else "", text, count=1)
    elif block:
        new, n = re.subn(r'\n(?=[ \t]*<ul class="place-list(?: place-list-thumbs)?">)',
                         lambda _: "\n" + block + "\n", text, count=1)
        if not n:
            raise SystemExit(f"{html_path}: no list of neighborhoods to put the map above")
    else:
        new = text
    new = city_list_thumbs(city_dir, new)
    if new != text:
        html_path.write_text(new, encoding="utf-8")
    return True


def cmd_city_map(args) -> int:
    if write_city_map(ROOT / args.city):
        print(f"wrote the neighborhoods map on {args.city}/index.html")
    return 0


# --------------------------------------------------------------------------
# The homepage map's lot cache
# --------------------------------------------------------------------------
# The homepage map draws no third-party basemap. It is the city's own lines:
# the 41 Analysis Neighborhoods, the street centrelines and every lot, all from
# DataSF, fetched here once and committed under shared/map/ so a deploy never
# depends on DataSF being up (the same terms as a hub's boundary in hub.json).
# `build_map_index.py` then reads this cache to say which lots carry a page.
#
#   shared/map/areas.json       the neighborhoods, with name, slug and source
#   shared/map/streets.json     centrelines, each with its name and class
#   shared/map/lots/<slug>.json every lot in a neighborhood (a lot belongs to
#                               the neighborhood its bounding box centres in)
#
# Coordinates are packed: whole numbers of a millionth of a degree (~0.1 m),
# each ring as its first point less the file's origin and then the step from
# one point to the next, closing point dropped. The homepage unpacks them;
# the format is ~3x smaller than GeoJSON before gzip. Refresh with
#   python3 scripts/seed_pages.py lots
MAP_DIR = ROOT / "shared" / "map"
DS_PARCELS = "acdm-wktn"
DS_STREETS = "3psu-pn9h"
LOT_TOLERANCE_M = 0.4       # Douglas–Peucker, metres: under a pixel at zoom 19
STREET_TOLERANCE_M = 1.0
AREA_TOLERANCE_M = 3.0
# Street layers that are not streets a reader walks: unbuilt "paper" streets
# and the pseudo-segments that close the network over water.
STREET_SKIP_LAYERS = {"PAPER", "PAPER_FWYS", "PAPER_WATER", "PSEUDO"}
_KX = 111320 * math.cos(math.radians(37.76))   # metres per degree, here
_KY = 110540


def _dp_m(points: list, eps: float) -> list:
    """Douglas–Peucker on one ring or line, tolerance in metres."""
    if len(points) < 3:
        return points
    keep = {0, len(points) - 1}
    stack = [(0, len(points) - 1)]
    while stack:
        i, j = stack.pop()
        ax, ay = points[i][0] * _KX, points[i][1] * _KY
        bx, by = points[j][0] * _KX, points[j][1] * _KY
        dx, dy = bx - ax, by - ay
        L = dx * dx + dy * dy
        far, far_d = None, eps
        for q in range(i + 1, j):
            px, py = points[q][0] * _KX, points[q][1] * _KY
            t = 0 if L == 0 else max(0, min(1, ((px - ax) * dx + (py - ay) * dy) / L))
            d = math.hypot(px - ax - t * dx, py - ay - t * dy)
            if d > far_d:
                far, far_d = q, d
        if far is not None:
            keep.add(far)
            stack += [(i, far), (far, j)]
    return [points[k] for k in sorted(keep)]


def _pack(coords: list, origin: tuple) -> list:
    """One ring or line as origin-relative, then delta, whole microdegrees."""
    ox, oy = origin
    out, px, py = [], None, None
    for x, y in coords:
        ix, iy = round(x * 1e6), round(y * 1e6)
        if px is None:
            out += [ix - ox, iy - oy]
        elif (ix, iy) != (px, py):
            out += [ix - px, iy - py]
        px, py = ix, iy
    return out


def _unpack(flat: list, origin: tuple) -> list:
    ox, oy = origin
    x, y = flat[0] + ox, flat[1] + oy
    pts = [(x / 1e6, y / 1e6)]
    for i in range(2, len(flat), 2):
        x += flat[i]
        y += flat[i + 1]
        pts.append((x / 1e6, y / 1e6))
    return pts


def unpack_polygons(packed: list, origin: tuple) -> list:
    """[[ring, ring…], …] packed → GeoJSON MultiPolygon coordinates, closed."""
    out = []
    for poly in packed:
        rings = []
        for flat in poly:
            r = _unpack(flat, origin)
            rings.append(r + [r[0]])
        out.append(rings)
    return out


def _pack_polygons(polys: list, origin: tuple, eps: float) -> list:
    out = []
    for poly in polys:
        rings = []
        for ring in poly:
            r = _dp_m(ring, eps)
            if r and r[0] == r[-1]:
                r = r[:-1]
            if len(r) >= 3:
                rings.append(_pack(r, origin))
        if rings:
            out.append(rings)
    return out


def _polys_bbox(polys: list) -> tuple:
    xs = [p[0] for poly in polys for ring in poly for p in ring]
    ys = [p[1] for poly in polys for ring in poly for p in ring]
    return min(xs), min(ys), max(xs), max(ys)


def _in_ring(x, y, ring) -> bool:
    inside = False
    for (x1, y1), (x2, y2) in zip(ring, ring[1:]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            inside = not inside
    return inside


def polygons_contain(polys: list, x: float, y: float) -> bool:
    return any(_in_ring(x, y, p[0]) and not any(_in_ring(x, y, h) for h in p[1:])
               for p in polys)


def _fetch_all(dataset: str, select: str, where: str, page: int = 50000) -> list:
    rows, offset = [], 0
    while True:
        chunk = api_get(dataset, {"$select": select, "$where": where, "$order": ":id",
                                  "$limit": page, "$offset": offset}, budget=900)
        rows += chunk
        print(f"    {dataset}: {len(rows)} rows", flush=True)
        if len(chunk) < page:
            return rows
        offset += page


def _dump_compact(path: Path, obj) -> int:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(obj, separators=(",", ":"), ensure_ascii=False) + "\n"
    path.write_text(text, encoding="utf-8")
    return len(text.encode())


def cmd_lots(args) -> int:
    """Refresh shared/map/ — the homepage map's neighborhoods, streets and lots."""
    retrieved = args.retrieved or date.today().isoformat()
    origin = (-122520000, 37700000)
    print("==> neighborhoods")
    label, field, geom_key = BOUNDARY_DATASETS[DS_ANALYSIS_NEIGHBORHOODS]
    nh = api_get(DS_ANALYSIS_NEIGHBORHOODS, {"$select": f"{field},{geom_key}", "$limit": 100})
    areas = []
    for r in sorted(nh, key=lambda r: r[field]):
        g = r[geom_key]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        areas.append({"slug": slugify(r[field]), "name": r[field], "polys": polys,
                      "bbox": _polys_bbox(polys)})
    print(f"    {len(areas)} {label}")

    def area_of(x, y):
        for a in areas:
            b = a["bbox"]
            if b[0] <= x <= b[2] and b[1] <= y <= b[3] and polygons_contain(a["polys"], x, y):
                return a["slug"]
        return None

    print("==> lots")
    parcels = _fetch_all(DS_PARCELS, "mapblklot,blklot,zoning_code,shape", "active=true")
    lots, seen = {a["slug"]: [] for a in areas}, set()
    public = {(r.get("mapblklot") or r["blklot"]) for r in parcels
              if (r.get("zoning_code") or "").startswith("P")}
    outside = 0
    for r in sorted(parcels, key=lambda r: r.get("blklot") or ""):
        m = r.get("mapblklot") or r.get("blklot")
        if not m or m in seen or not r.get("shape"):
            continue
        seen.add(m)   # condo units share their building's map lot and outline
        polys = r["shape"]["coordinates"] if r["shape"]["type"] == "MultiPolygon" \
            else [r["shape"]["coordinates"]]
        b = _polys_bbox(polys)
        a = area_of((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
        # An L-shaped or sliver lot can centre in the street beside it; then
        # the first of its corners that lands in a neighborhood decides.
        for x, y in ([] if a else polys[0][0]):
            a = area_of(x, y)
            if a:
                break
        if not a:
            outside += 1
            continue
        packed = _pack_polygons(polys, origin, LOT_TOLERANCE_M)
        if packed:
            lots[a].append([m, 1 if m in public else 0, packed])
    total = 0
    for slug, rows in lots.items():
        total += _dump_compact(MAP_DIR / "lots" / f"{slug}.json", {"o": list(origin), "lots": rows})
    print(f"    {len(seen)} lots, {outside} outside every neighborhood, {total / 1e6:.1f} MB")

    print("==> streets")
    rows = _fetch_all(DS_STREETS, "streetname,layer,classcode,line", "active=true")
    names, idx, streets = [], {}, []
    for r in rows:
        if r.get("layer") in STREET_SKIP_LAYERS or not r.get("line"):
            continue
        g = r["line"]
        name = re.sub(r"\b(\d+)(St|Nd|Rd|Th)\b", lambda m: m[1] + m[2].lower(),
                      (r.get("streetname") or "").title())
        if name not in idx:
            idx[name] = len(names)
            names.append(name)
        for line in g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]:
            streets.append([idx[name], int(r.get("classcode") or 5),
                            _pack(_dp_m(line, STREET_TOLERANCE_M), origin)])
    n = _dump_compact(MAP_DIR / "streets.json", {"o": list(origin), "names": names, "s": streets})
    print(f"    {len(streets)} segments, {n / 1e6:.1f} MB")

    sources = {
        "areas": {"dataset": label, "url": f"https://data.sf.gov/d/{DS_ANALYSIS_NEIGHBORHOODS}"},
        "lots": {"dataset": "Parcels — Active and Retired", "url": f"https://data.sf.gov/d/{DS_PARCELS}",
                 "query": f"https://data.sf.gov/resource/{DS_PARCELS}.json?$where=active=true"},
        "streets": {"dataset": "Streets — Active and Retired", "url": f"https://data.sf.gov/d/{DS_STREETS}",
                    "query": f"https://data.sf.gov/resource/{DS_STREETS}.json?$where=active=true"},
    }
    n = _dump_compact(MAP_DIR / "areas.json", {
        "retrieved": retrieved, "sources": sources, "o": list(origin),
        "areas": [{"slug": a["slug"], "name": a["name"],
                   "g": _pack_polygons(a["polys"], origin, AREA_TOLERANCE_M)} for a in areas]})
    print(f"==> areas.json {n / 1e3:.0f} KB, retrieved {retrieved}")
    return 0


# --------------------------------------------------------------------------
# Public restrooms on the homepage map
# --------------------------------------------------------------------------
# The map's toilet icons: every restroom in DataSF's Public Bathrooms and Water
# Fountains (wfq4-upmv, the dataset behind the "Map of Public Bathrooms" view
# sxtt-wsyn). They get no pages — a restroom is not a building — only a card on
# the map, so this writes one small committed file, shared/map/restrooms.json,
# with each card's lines already worded. Values that tell a reader nothing are
# left out: an unnamed "Restrooms" takes its park's name, an address that is
# the whole park's mailing address gives way to the park, and "publicly
# accessible" (the default) is not said. Refresh with
#   python3 scripts/seed_pages.py restrooms
DS_RESTROOMS = "wfq4-upmv"
RESTROOMS_VIEW = "sxtt-wsyn"
_GENERIC_RESTROOM = re.compile(
    r"^(?:(?:north|south|east|west|upper|lower|main)\s+)?(?:restrooms?|toilets?)$", re.I)


def _clock(hhmmss: str) -> str:
    h, m = (int(x) for x in hhmmss.split(":")[:2])
    h %= 24
    suffix = "AM" if h < 12 else "PM"
    h12 = h % 12 or 12
    return f"{h12}{':%02d' % m if m else ''} {suffix}"


def _restroom_hours(r: dict) -> str:
    days = (r.get("public_access_days") or "").strip()
    start, end = r.get("public_access_hours_open"), r.get("public_access_hours_close")
    m = re.match(r"close time:\s*(\d{1,2})(?::(\d\d))?\s*(am|pm)", days, re.I)
    if m:
        return f"Closes {int(m[1])}{':' + m[2] if m[2] else ''} {m[3].upper()}"
    if days.lower() == "special events":
        return "Open for special events"
    if start and end:
        if start.startswith("00:00") and end.startswith("24:00"):
            return "Open 24 hours" if days in ("", "Daily") else f"{days}, 24 hours"
        span = f"{_clock(start)}\u2013{_clock(end)}"
        return f"{days}, {span}" if days else span
    return ""


def restroom_card(r: dict) -> dict:
    """One restroom as its map card: x, y, then t(itle), s(ub), h(ours), a(ccess), n(ote)."""
    name = re.sub(r"\s+", " ", (r.get("name") or "").strip())
    # Rec and Park files Golden Gate Park by its maintenance sections.
    park = re.sub(r"\s+-\s+Section\s+\d+$", "", (r.get("park") or "").strip())
    addr = re.sub(r"\s*\(JCDecaux\)$", "", (r.get("address") or "").strip())
    title, sub = name, ""
    if park and (not name or _GENERIC_RESTROOM.match(name)):
        title = park
        if name and not re.match(r"^(restrooms?|toilets?)$", name, re.I):
            sub = name[0] + name[1:].lower()
    elif park and park.lower() not in name.lower():
        sub = park
    elif addr and addr.lower() not in name.lower():
        sub = addr
    note = (r.get("notes") or "").strip()
    if note and re.sub(r"\W", "", note.lower()) in re.sub(r"\W", "", name.lower()):
        note = ""
    out = {"x": round(float(r["longitude"]), 6), "y": round(float(r["latitude"]), 6),
           "t": title or "Public restroom", "s": sub, "h": _restroom_hours(r),
           "a": "Limited public access" if r.get("access") == "limited_access" else "",
           "n": note}
    return {k: v for k, v in out.items() if v != ""}


def cmd_restrooms(args) -> int:
    """Refresh shared/map/restrooms.json — the homepage map's toilet icons."""
    retrieved = args.retrieved or date.today().isoformat()
    rows = api_get(DS_RESTROOMS, {"resource_type": "restroom", "$limit": 5000,
                                  "$order": "name"})
    cards = [restroom_card(r) for r in rows if r.get("latitude") and r.get("longitude")]
    cards = [c for c in cards if -122.62 < c["x"] < -122.28 and 37.6 < c["y"] < 37.93]
    n = _dump_compact(MAP_DIR / "restrooms.json", {
        "retrieved": retrieved,
        "source": {"dataset": "San Francisco Public Bathrooms and Water Fountains",
                   "url": f"https://data.sf.gov/d/{RESTROOMS_VIEW}",
                   "query": f"https://data.sf.gov/resource/{DS_RESTROOMS}.json"
                            "?resource_type=restroom"},
        "r": cards})
    print(f"==> restrooms.json: {len(cards)} restrooms, {n / 1e3:.0f} KB, retrieved {retrieved}")
    return 0


def read_lot_cache() -> tuple[dict, dict]:
    """(areas by slug, lots by id) from shared/map/, unpacked.

    Each lot: {"area", "z", "polys", "bbox"}. Empty when there is no cache yet."""
    path = MAP_DIR / "areas.json"
    if not path.exists():
        return {}, {}
    doc = json.loads(path.read_text(encoding="utf-8"))
    areas, lots = {}, {}
    for a in doc["areas"]:
        polys = unpack_polygons(a["g"], tuple(doc["o"]))
        areas[a["slug"]] = {**a, "polys": polys, "bbox": _polys_bbox(polys)}
        f = MAP_DIR / "lots" / f"{a['slug']}.json"
        if not f.exists():
            continue
        lf = json.loads(f.read_text(encoding="utf-8"))
        for m, z, packed in lf["lots"]:
            polys = unpack_polygons(packed, tuple(lf["o"]))
            lots[m] = {"area": a["slug"], "z": z, "polys": polys, "bbox": _polys_bbox(polys)}
    return areas, lots


# --------------------------------------------------------------------------
# Historic-district hubs
# --------------------------------------------------------------------------
# The fourth page type, and the only aggregation on this site that isn't the
# containment tree. A historic district is a real subject with a record of its
# own — the city's surveys drew its boundary, dated its period of significance
# and set down its standing on the registers — which is what separates it from
# a facet. Decade, zoning and property-class lists have no such record behind
# them and are deliberately not built.
#
# They sit at city level rather than under a neighborhood because a district is
# not contained by one: the Chinatown Historic District runs through five
# neighborhood directories and Kearny-Market-Mason-Sutter through six.
DISTRICTS_DIR = "historic-districts"
DISTRICTS_TITLE = "Historic districts"

# Below this a district's list says nothing the one or two pages carrying it
# don't already say, and a list that thin is a doorway page rather than an
# encyclopedia entry. Those pages keep their district panel; it just has
# nowhere to link.
DISTRICT_MIN_PAGES = 5

DISTRICT_DATASET_URL = "https://data.sfgov.org/resource/63x5-g3m4.json"

# Read off the *name*, not off `split_district_name`'s lifted type phrase,
# which lowercases it. Six districts in the data are an Extension sharing a
# base name with the district they extend, so dropping the qualifier would put
# two districts at one URL.
DISTRICT_QUALIFIER = re.compile(r"\s+(Extension|Addition|\(Discontiguous\))$")


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower().replace("&", " and ")).strip("-")


def district_short_name(name: str) -> str:
    """"Duboce Triangle Historic District Extension" -> "Duboce Triangle Extension".

    The parent directory already says these are historic districts, so the slug
    and the breadcrumb drop the type phrase and keep the qualifier.
    """
    base, _kind = split_district_name(name)
    if base == name:
        return name          # no type phrase to lift; the name is all there is
    m = DISTRICT_QUALIFIER.search(name)
    return f"{base} {m.group(1)}" if m else base


def district_slug(name: str) -> str:
    return slugify(district_short_name(name))


DISTRICT_FIELDS = ("california_register_status", "national_register_status",
                   "article_10_11_status", "local_landmark_protection",
                   "period_of_significance")


def merge_district_records(name: str, records: list) -> dict:
    """One district record out of the many copies of it the pages carry.

    Three districts disagree with themselves. The survey holds two rows over
    the same ground under one name — one carrying an Article 10 designation,
    the other a register listing — and only some parcels fall inside the second
    row's boundary. `merge_districts` already takes the stronger status where
    both rows cover one parcel, so what is left here is a real split in the
    data rather than a merge bug.

    The hub reports what the pages beneath it report: the majority value, ties
    broken toward the stronger standing and then alphabetically so a rebuild is
    deterministic. Taking the strongest value outright would put the hub in
    contradiction with twenty-three of the twenty-four pages it lists.
    """
    out = {"name": name}
    for key in DISTRICT_FIELDS:
        vals = [r[key] for r in records if r.get(key) not in (None, "")]
        if not vals:
            continue
        counts = collections.Counter(vals)
        out[key] = max(counts, key=lambda v: (counts[v],
                                              -STANDING_RANK[standing_tier(str(v))],
                                              str(v)))
    return out


def districts_named(rec: dict) -> dict:
    """Every district this page stands in: name -> the record it carries for it.

    Both memberships count. A parcel inside overlapping districts headlines one
    under `historic_district` and records the rest under `also_in_districts`;
    to a district those are the same fact, and reading only the headline would
    lose seven districts outright — every one of the forty buildings in the
    Liberty Street Historic District headlines Liberty Hill instead.

    `validate.py` calls this too, so the hub and the check that the hub is
    current read membership by one rule rather than two.
    """
    found: dict = {}
    primary = district_record(rec)
    if primary.get("name"):
        found[primary["name"]] = primary
    for other in rec.get("also_in_districts") or []:
        if other.get("name") and other["name"] not in found:
            found[other["name"]] = other
    return found


def district_memberships(city_dir: Path) -> dict:
    """district name -> [(page_dir, rec, its district record)] across the city."""
    out: dict = collections.defaultdict(list)
    for data_path in sorted(city_dir.rglob("data.json")):
        page_dir = data_path.parent
        if not ADDRESS_DIR.match(page_dir.name):
            continue
        try:
            rec = json.loads(data_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            print(f"  {data_path}: invalid JSON — skipped", file=sys.stderr)
            continue
        for name, d in districts_named(rec).items():
            out[name].append((page_dir, rec, d))
    return out


def district_members(pages: list) -> list:
    """One row per building on a district hub, in the order the page lists them.

    Grouped by street and then by number, which is how a reader walks a
    district; ordering by number alone would interleave four streets.
    """
    rows = []
    for page_dir, rec, d in pages:
        street_dir = page_dir.parent
        # A parcel that is wholly a park or plaza is listed as the place and
        # links to its page: the address page is only a stub forwarding there.
        place = parcel_place(rec)
        rows.append({
            "path": place[0] if place else
                    "/" + page_dir.relative_to(ROOT).as_posix() + "/",
            "title": place[1] if place else page_title(rec),
            # The district is the whole page here, so the hook doesn't repeat
            # it — and a building in two districts would otherwise name the
            # other one on this hub's list.
            "hook": hook_for(rec, with_district=False),
            "street_path": "/" + street_dir.relative_to(ROOT).as_posix() + "/",
            "street": page_title(rec).split(" ", 1)[-1],
            "area_path": "/" + street_dir.parent.relative_to(ROOT).as_posix() + "/",
            "number": page_dir.name,
            "year_built": (rec.get("parcel") or {}).get("year_built"),
            # What DBI holds, not what the page shows — same rule as a street
            # hub's permit tile.
            "permits": ((rec.get("permit_summary") or {}).get("count_on_file")
                        or len(rec.get("permits", []))),
            "sources": rec.get("sources", []),
            "record": d,
        })
    rows.sort(key=lambda r: (r["street"], r["street_path"], num_key(r["number"])))
    return rows


@functools.cache
def area_display(area_path: str) -> str:
    """A neighborhood's own name for itself, off the h1 of its hub.

    The slug can't be reversed into it — "castro" is filed as "Castro / Eureka
    Valley" and "lone-mountain" as "Lone Mountain / USF".
    """
    md = ROOT / area_path.strip("/") / "index.md"
    if md.exists():
        for line in md.read_text(encoding="utf-8").splitlines():
            if line.startswith("# "):
                return line[2:].strip()
    return " ".join(w.capitalize()
                    for w in area_path.strip("/").split("/")[-1].split("-"))


def district_standing_clause(d: dict) -> str:
    """The one thing about a district's paperwork worth putting on a hub line.

    A local designation outranks a register for the same reason it outranks the
    name's own type in the panel eyebrow: it is what the district *is*.
    """
    a = d.get("article_10_11_status") or ""
    if a.startswith("Article 10"):
        return "An Article 10 city landmark district"
    if a.startswith("Article 11"):
        return "An Article 11 conservation district"
    rows = standing_rows(d)
    return rows[0][1] if rows else ""


def district_hook(d: dict, n_pages: int, n_streets: int) -> str:
    """A district's line on the index — standing, dates, and how much is here.

    Deliberately not where the district is: naming neighborhoods would put an
    article in front of half of them and not the other half ("in the Mission",
    "in Hayes Valley"), and the district's own page carries that list.
    """
    streets = "one street" if n_streets == 1 else f"{n_streets:,} streets"
    where = f"{n_pages:,} buildings documented on {streets}"
    clause = district_standing_clause(d)
    pos = (d.get("period_of_significance") or "").strip()
    if clause and pos and pos.upper() != "N/A":
        return f"{clause}, significant {pos}; {where}."
    if clause:
        return f"{clause}; {where}."
    return f"{where.capitalize()}."


def hub_shell(path: str, title: str, desc: str, crumbs: str, main_html: str,
              sources: str, feedback_title: str, ld: list = None) -> str:
    """The shared page chrome for the two historic-district page types.

    The skeleton in shared/BLOCKS.md, written once because these two writers
    produce it identically. The street and neighborhood hubs predate this and
    keep their own copy — routing them through here would re-render every hub
    on the site for no change a reader could see.
    """
    ld_blocks = "".join("\n" + ld_block(obj) for obj in ld or ())
    sources_block = ""
    if sources:
        sources_block = ('  <section class="sources">\n    <h2>Sources</h2>\n'
                         f'    <ul>\n{sources}\n    </ul>\n  </section>\n')
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(head_title(title))}</title>
  <meta name="description" content="{esca(desc)}">
  <link rel="canonical" href="{SITE}{path}">
{ICON_LINKS}
{CSS_LINK}
{HUGEICONS_LINK}
  <script type="module" src="/shared/site.js"></script>{ld_blocks}
</head>
<body>
<header class="site-header">
  <a class="wordmark" href="/">Know This Place</a>
  <nav class="breadcrumb" aria-label="Breadcrumb">
{crumbs}
  </nav>
</header>

<main>
{main_html}</main>

<footer class="site-footer">
{sources_block}  <p class="feedback-cta">
    <a href="{feedback_url(feedback_title, path)}">Request an edit</a>
  </p>
  <p class="colophon">Know This Place is an
  <a href="{REPO}">open source</a> project by <a href="https://stanfordrosenthal.com">Stanford Rosenthal</a>.</p>
  <p class="land-ack">Created with care in Yelamu, also known as San Francisco, on the unceded, traditional Tribal lands of the Ramaytush &amp; Muwekma Ohlone people.</p>
</footer>
</body>
</html>
"""


def stat_tiles_html(tiles: list, indent: str) -> str:
    return "\n".join(
        f'{indent}<div class="stat">{icon_html(i)}'
        f'<span class="stat-val">{v}</span>'
        f'<span class="stat-label">{esc(label)}</span></div>'
        for i, v, label in tiles)


def place_list_html(items: list, indent: str) -> str:
    """The list markup every hub uses — and the markup `validate.check_hub_sync`
    reads back, so each line written here has a matching bullet in index.md."""
    return "\n".join(
        f'{indent}<li><a href="{esca(href)}">{esc(label)}</a><br>\n'
        f'{indent}  <span class="hook">{esc(hook)}</span></li>'
        for href, label, hook in items)


def district_sources_html(name: str, members: list) -> str:
    """The footer for a district hub: the survey the district record comes from.

    The counts and the date span are read off the pages listed on the page,
    each of which carries its own footer — the same way a street hub cites
    nothing of its own. What this page states that they don't is the district's
    record, and that is this one dataset. The query is the district's own row
    by name rather than the point-intersect query a parcel page ran; the
    retrieval date is the most recent one across the pages listed here.
    """
    seen = collections.Counter()
    names: dict = {}
    retrieved: dict = collections.defaultdict(list)
    for m in members:
        for s in m["sources"]:
            if s.get("id") in ("sf-historic-districts", "sf-planning"):
                seen[s["id"]] += 1
                names.setdefault(s["id"], s.get("name") or s["id"])
                if s.get("retrieved"):
                    retrieved[s["id"]].append(s["retrieved"])
    if "sf-historic-districts" in seen:
        sid = "sf-historic-districts"
    elif seen:
        sid = seen.most_common(1)[0][0]
    else:
        return ""
    query = f"{DISTRICT_DATASET_URL}?name_1={urllib.parse.quote(name, safe='')}"
    rec = {"sources": [{"id": sid, "name": names[sid], "query": query,
                        "retrieved": max(retrieved[sid]) if retrieved[sid] else None}]}
    return sources_html(rec)


KNOWN_DISTRICT_HUB_SECTIONS = (re.compile(r"^streets$", re.I),
                               re.compile(r"^buildings$", re.I))
KNOWN_DISTRICT_INDEX_SECTIONS = (re.compile(r"^districts documented so far$", re.I),)


def write_district_hub(dist_dir: Path, name: str, members: list) -> bool:
    """Write one district's index.md + index.html. False if it refused to.

    It refuses for the reason `write_street_hub` does: a hub that has grown
    sections this template has no room for is a person's page from then on, and
    the generator has no way to merge them back in.
    """
    extra = hub_extra_sections(dist_dir, KNOWN_DISTRICT_HUB_SECTIONS)
    if extra:
        print(f"  {dist_dir}: skipping — hand-written section(s) "
              f"{', '.join(extra)} beyond the generated template; "
              f"update the lists by hand instead", file=sys.stderr)
        return False

    d = merge_district_records(name, [m["record"] for m in members])
    short = district_short_name(name)
    path = f"/san-francisco/{DISTRICTS_DIR}/{district_slug(name)}/"

    streets: dict = {}
    for m in members:
        s = streets.setdefault(m["street_path"], {"name": m["street"], "n": 0,
                                                  "area": m["area_path"]})
        s["n"] += 1
    areas = collections.Counter(m["area_path"] for m in members)

    years = sorted(m["year_built"] for m in members if m["year_built"])
    n_permits = sum(m["permits"] for m in members)

    tiles = [("ic-home", f"{len(members):,}", "Buildings documented")]
    if years:
        span = (f"{years[0]}<small>–{years[-1]}</small>" if years[0] != years[-1]
                else f"{years[0]}")
        tiles.append(("ic-calendar", span, "Construction dates"))
    tiles.append(("ic-pin", f"{len(streets):,}", "Streets"))
    tiles.append(("ic-permit", f"{n_permits:,}", "Permit records"))

    lead = hub_lead(dist_dir,
                    f"The buildings documented here so far inside the {name}, "
                    f"and the streets it runs through.")

    # A street name is not unique across the city: a district spanning two
    # neighborhoods can hold two different Market Streets. Say which, but only
    # where it is actually ambiguous.
    repeated = {n for n, c in collections.Counter(
        s["name"] for s in streets.values()).items() if c > 1}
    street_items = []
    for href in sorted(streets, key=lambda h: (streets[h]["name"], h)):
        s = streets[href]
        label = (f"{s['name']}, {area_display(s['area'])}"
                 if s["name"] in repeated else s["name"])
        street_items.append((href, label,
                             f"{s['n']:,} documented building"
                             f"{'' if s['n'] == 1 else 's'} inside the district."))
    building_items = [(m["path"], m["title"], m["hook"]) for m in members]

    # Both lists (streets, buildings) are pure projections of `members` and
    # carry no hand content — see the equivalent note in `write_street_hub`
    # (#151) — so only the lead and this note live in index.md; index.html
    # alone carries the lists.
    md = [f"# {name}", "", lead, "",
          "The district record is the city's; the buildings beneath it are",
          "generated from the DataSF datasets listed in each page's Sources",
          "footer, and are corrected by hand as readers write in.", ""]
    (dist_dir / "index.md").write_text("\n".join(md), encoding="utf-8")

    # Identity, so tags rather than tiles (shared/AGENTS.md): what kind of
    # district it is, and when it mattered. Its standing on the registers is a
    # separate question and takes the `.standing` list below.
    tags = [("ic-plan", district_eyebrow(d, split_district_name(name)[1]))]
    pos = (d.get("period_of_significance") or "").strip()
    if pos and pos.upper() != "N/A":
        tags.append(("ic-calendar", f"Significant {pos}"))
    tags_block = "\n".join(f'    <li class="tag">{icon_html(i)}'
                           f'{esc(label)}</li>' for i, label in tags)

    aside = ""
    rows = standing_rows(d)
    if rows:
        lines = []
        for tier, sentence in rows:
            cls = ' class="is-none"' if tier == "none" else ""
            lines.append(f'          <li{cls}><span class="ic '
                         f'{STANDING_ICON[tier]}"></span>{esc(sentence)}</li>')
        aside += ('      <section class="panel">\n'
                  '        <h3>Designation</h3>\n'
                  '        <ul class="standing">\n'
                  + "\n".join(lines) + '\n        </ul>\n'
                  '      </section>\n')
    area_rows = "\n".join(
        f'          <div class="spec"><span class="ic ic-pin"></span>'
        f'<span class="spec-k"><a href="{esca(href)}">{esc(area_display(href))}</a>'
        f'</span><span class="spec-v">{n:,}</span></div>'
        for href, n in sorted(areas.items(), key=lambda kv: (-kv[1], kv[0])))
    aside += ('      <section class="panel">\n'
              '        <h3>Neighborhoods</h3>\n'
              f'        <dl class="speclist">\n{area_rows}\n        </dl>\n'
              '      </section>\n')

    main_html = f"""  <h1>{esc(name)}</h1>
  <ul class="tags">
{tags_block}
  </ul>

  <p class="lead">{esc(lead)}</p>

  <div class="stats">
{stat_tiles_html(tiles, "    ")}
  </div>

  <div class="cols">
    <div class="main">
      <div class="section-head"><span class="ic ic-pin"></span><h2>Streets</h2></div>
      <ul class="place-list">
{place_list_html(street_items, "        ")}
      </ul>

      <div class="section-head"><i class="hgi-stroke hgi-city-03"></i><h2>Buildings</h2></div>
      <ul class="place-list">
{place_list_html(building_items, "        ")}
      </ul>
    </div>

    <aside class="aside">
{aside}    </aside>
  </div>
"""

    n_streets = len(streets)
    desc = (f"{name}, San Francisco: {len(members):,} documented building"
            f"{'' if len(members) == 1 else 's'} on "
            f"{'one street' if n_streets == 1 else f'{n_streets:,} streets'}, "
            f"with construction dates, permits and the district's register "
            f"standing, fully cited.")
    crumbs = (f'    <a href="/san-francisco/">San Francisco</a>{CRUMB_SEP}\n'
              f'    <a href="/san-francisco/{DISTRICTS_DIR}/">{DISTRICTS_TITLE}</a>{CRUMB_SEP}\n'
              f'    <span aria-current="page">{esc(short)}</span>')
    (dist_dir / "index.html").write_text(
        hub_shell(path, f"{name}, San Francisco", desc, crumbs, main_html,
                  district_sources_html(name, members), name,
                  ld=[breadcrumb_ld([
                          ("San Francisco", "/san-francisco/"),
                          (DISTRICTS_TITLE, f"/san-francisco/{DISTRICTS_DIR}/"),
                          (short, None)]),
                      # The buildings, not the streets: the streets list above
                      # them is a way into the same set, and declaring both
                      # would state one collection twice.
                      collection_ld(path, name, desc,
                                    [(m["title"], m["path"]) for m in members])]),
        encoding="utf-8")
    return True


def write_districts_index(index_dir: Path, listed: list, held_back: int) -> bool:
    """The index at /san-francisco/historic-districts/.

    `listed` is (name, merged record, buildings, streets, area paths) per
    district that earned a page, in the order the index shows them.
    """
    extra = hub_extra_sections(index_dir, KNOWN_DISTRICT_INDEX_SECTIONS)
    if extra:
        print(f"  {index_dir}: skipping — hand-written section(s) "
              f"{', '.join(extra)} beyond the generated template; "
              f"update the list by hand instead", file=sys.stderr)
        return False

    items = [(f"{district_slug(name)}/", name, district_hook(d, n_pages, n_streets))
             for name, d, n_pages, n_streets, _areas in listed]
    n_buildings = sum(n for _name, _d, n, _s, _a in listed)
    n_areas = len({a for *_head, areas in listed for a in areas})

    lead = hub_lead(index_dir,
                    "The historic districts San Francisco's surveys have drawn, "
                    "and the buildings documented inside each one. A district "
                    "page lists every building here that stands within it, and "
                    "the streets it runs through.")
    held = (f"{held_back:,} further district{'' if held_back == 1 else 's'} named "
            f"on the pages here hold fewer than {DISTRICT_MIN_PAGES} documented "
            f"buildings, and have no page yet.")

    # The list is a projection of `listed`, regenerated wholesale each run —
    # no hand content, so (per #151) it lives only in index.html.
    md = [f"# {DISTRICTS_TITLE}", "", lead, "", held, ""]
    (index_dir / "index.md").write_text("\n".join(md), encoding="utf-8")

    tiles = [("ic-plan", f"{len(items):,}", "Districts"),
             ("ic-home", f"{n_buildings:,}", "Buildings documented"),
             ("ic-pin", f"{n_areas:,}", "Neighborhoods")]
    main_html = f"""  <h1>{DISTRICTS_TITLE}</h1>
  <p class="lead">{esc(lead)}</p>

  <div class="stats">
{stat_tiles_html(tiles, "    ")}
  </div>

  <div class="section-head"><span class="ic ic-plan"></span><h2>Districts documented so far</h2></div>
  <ul class="place-list">
{place_list_html(items, "    ")}
  </ul>

  <p>{esc(held)}</p>
"""
    desc = (f"The {len(items):,} San Francisco historic districts with buildings "
            f"documented on Know This Place: {n_buildings:,} buildings across "
            f"{n_areas:,} neighborhoods, with register standing and periods of "
            f"significance, fully cited.")
    crumbs = (f'    <a href="/san-francisco/">San Francisco</a>{CRUMB_SEP}\n'
              f'    <span aria-current="page">{DISTRICTS_TITLE}</span>')
    (index_dir / "index.html").write_text(
        hub_shell(f"/san-francisco/{DISTRICTS_DIR}/",
                  f"{DISTRICTS_TITLE}, San Francisco", desc, crumbs, main_html,
                  "", f"{DISTRICTS_TITLE}, San Francisco",
                  ld=[breadcrumb_ld([("San Francisco", "/san-francisco/"),
                                     (DISTRICTS_TITLE, None)]),
                      collection_ld(f"/san-francisco/{DISTRICTS_DIR}/",
                                    DISTRICTS_TITLE, desc,
                                    [(label, f"/san-francisco/{DISTRICTS_DIR}/{href}")
                                     for href, label, _hook in items])]),
        encoding="utf-8")
    return True


# --------------------------------------------------------------------------
# Commands
# --------------------------------------------------------------------------
def make_ctx(args, data: dict) -> dict:
    return {
        "city": args.city, "area": args.area,
        "city_display": " ".join(w.capitalize() for w in args.city.split("-")),
        "state": "CA",
        "roll_year": data["roll_year"],
        "retrieved": args.retrieved or date.today().isoformat(),
        "historic": {h["apn"]: h for h in data["historic"] if h.get("apn")},
        "districts": data["districts"],
    }


def existing_pages_by_apn() -> dict:
    """APN -> page path, across the whole content tree.

    One building is one page, site-wide. A parcel already documented under
    another neighborhood directory must not be seeded a second time here.
    """
    index = {}
    for f in sorted(ROOT.rglob("san-francisco/**/data.json")):
        try:
            rec = json.loads(f.read_text())
        except json.JSONDecodeError:
            continue
        apn = (rec.get("apn") or "").replace("-", "")
        if apn:
            index[apn] = "/" + f.parent.relative_to(ROOT).as_posix() + "/"
    # A condominium unit's parcel is documented on its building's page.
    for f in sorted(ROOT.rglob(f"san-francisco/**/{UNIT_FILE}")):
        try:
            rec = json.loads(f.read_text())
        except json.JSONDecodeError:
            continue
        if rec.get("apn"):
            index.setdefault(rec["apn"], "/" + f.parent.parent.relative_to(ROOT).as_posix() + "/")
    return index


def load_all(args, with_permits: bool = True):
    """Everything the seeder needs: base datasets, inventory, permits attached."""
    data = load_base(args.neighborhood, refresh=getattr(args, "refresh", False))
    inv = build_inventory(data)
    if with_permits:
        blocks = {r["roll"]["block"] for r in inv
                  if r["status"] == "seedable" and (r["roll"] or {}).get("block")}
        attach_permits(inv, load_permits(args.neighborhood, blocks,
                                         refresh=getattr(args, "refresh", False)))
    return data, inv


def cmd_fetch(args) -> int:
    load_all(args)
    print("cache ready in .cache/")
    return 0


def cmd_plan(args) -> int:
    data, inv = load_all(args, with_permits=False)
    counts = collections.Counter(r["status"] for r in inv)
    print(f"roll year: {data['roll_year']}")
    print(f"parcels: {len(inv)}")
    for k, v in counts.most_common():
        print(f"  {v:>6}  {k}")
    by_street = collections.Counter(r["street_slug"] for r in inv if r["status"] == "seedable")
    print("\nseedable by street:")
    for k, v in sorted(by_street.items(), key=lambda kv: -kv[1]):
        print(f"  {v:>6}  {k}")
    print(f"\nTOTAL seedable: {sum(by_street.values())}")
    return 0


def cmd_seed(args) -> int:
    data, inv = load_all(args)
    ctx = make_ctx(args, data)
    only = set(args.street or [])
    excluded = AREA_EXCLUDE_STREETS.get((args.city, args.area), set()) | set(args.skip_street or [])
    covered = existing_pages_by_apn()
    written, skipped, elsewhere, touched_streets = 0, 0, 0, set()
    # Per-street counts of what was deliberately not turned into a page.
    not_covered: dict = collections.defaultdict(collections.Counter)
    for row in inv:
        if row["status"] != "seedable" and row["street_slug"]:
            not_covered[row["street_slug"]][row["status"]] += 1

    # Two parcels can share a street number — EAS gives 229 Douglass to both a
    # 1907 house and the 2008 one the assessor calls 229A. Writing both to the
    # same directory silently loses one, and inventing "229a" would create an
    # address the canonical EAS list doesn't have. So the parcel the assessor
    # numbers plainly keeps the page and its lettered sibling is deferred for a
    # human, the same way condominium parcels are.
    targets: dict = collections.defaultdict(list)
    for row in inv:
        if row["status"] != "seedable" or row["street_slug"] in excluded:
            continue
        if only and row["street_slug"] not in only:
            continue
        lead = row["numbers"][0].lower()
        targets[(row["street_slug"], lead)].append(row)
    deferred: dict = {}
    for (slug, lead), rows in targets.items():
        if len(rows) < 2:
            continue
        plain = [r for r in rows if lead.upper() in assessor_numbers(r["roll"] or {})]
        keep = plain[0] if len(plain) == 1 else None
        for r in rows:
            if r is not keep:
                deferred[r["apn"]] = (
                    f"{lead} {r['street_display']} — parcel {r['apn']} shares this "
                    f"street number; the assessor calls it "
                    f"{'/'.join(assessor_numbers(r['roll'] or {})) or 'unnumbered'}")

    for row in inv:
        if row["status"] != "seedable":
            continue
        if only and row["street_slug"] not in only:
            continue
        if row["street_slug"] in excluded:
            continue
        if row["apn"] in deferred:
            continue
        rec = build_record(row, ctx)
        prior_path = covered.get(row["apn"])
        if prior_path and prior_path != rec["path"]:
            # Already documented under another neighborhood directory.
            elsewhere += 1
            continue
        page_dir = ROOT / rec["path"].strip("/")
        existing = page_dir / "data.json"
        if existing.exists() or (page_dir / "index.html").exists():
            # The page exists. It belongs to whoever edits it next, by hand.
            skipped += 1
            touched_streets.add(page_dir.parent)
            continue
        page_dir.mkdir(parents=True, exist_ok=True)
        existing.write_text(json.dumps(rec, indent=2, ensure_ascii=False) + "\n",
                            encoding="utf-8")
        (page_dir / "index.html").write_text(render_html(rec), encoding="utf-8")
        written += 1
        touched_streets.add(page_dir.parent)

    rebuilt_hubs = sum(1 for street_dir in sorted(touched_streets)
                       if write_street_hub(street_dir, ctx, not_covered.get(street_dir.name)))
    n_streets = write_neighborhood_hub(ROOT / args.city / args.area, ctx)
    print(f"neighborhood hub lists {n_streets} street(s)")
    print(f"created {written} new page(s); left {skipped} existing page(s) "
          f"untouched; skipped {elsewhere} parcel(s) already documented under "
          f"another neighborhood; rebuilt {rebuilt_hubs} street hub(s)")
    if excluded:
        print(f"excluded streets (filed under another neighborhood): "
              f"{', '.join(sorted(excluded))}")
    if deferred:
        print(f"deferred for a human — {len(deferred)} parcel(s) share a street "
              f"number with another parcel:")
        for note in sorted(deferred.values()):
            print(f"  {note}")
    return 0


# --------------------------------------------------------------------------
# Render
#
# `seed` creates; `render` re-renders. The two never overlap: `seed` refuses to
# write into a directory that has a page, and `render` refuses to invent one
# where there is no `data.json`.
# --------------------------------------------------------------------------
RENDER_BACKLOG_PATH = ROOT / "scripts" / "render-backlog.txt"


def load_render_backlog() -> set:
    """The page directories `scripts/render-backlog.txt` grandfathers.

    That file lists pages whose committed `index.html` predates the parity
    check and is not what the renderer produces — hand-written prose, mostly,
    including the site's only address-to-address links written before there
    was an index to generate them from. `validate.py` reads it to excuse those
    pages from parity; `cmd_render` reads it to refuse to overwrite them,
    which is the half that was missing. Rendering one is how the drift gets
    destroyed rather than resolved, so it takes `--include-backlogged` and a
    person who has looked at the diff (issue #147's sweep).

    Returns paths relative to the repo root, as the file stores them.
    """
    if not RENDER_BACKLOG_PATH.exists():
        return set()
    return {ln.strip()
            for ln in RENDER_BACKLOG_PATH.read_text(encoding="utf-8").splitlines()
            if ln.strip() and not ln.lstrip().startswith("#")}


def renders(rec: dict) -> bool:
    """Whether this page's `index.html` is generated from its `data.json`.

    Every page is, unless its `data.json` says `"rendered": false`. The opt-out
    exists for a page whose HTML a person genuinely maintains by hand, and it
    is deliberately narrow, because it is not free: an opted-out page no longer
    tracks site-wide design changes, so the next time the stylesheet or a block
    changes it quietly falls behind. `validate.py` prints the opt-out count on
    every run for exactly that reason.

    Only an explicit `false` opts out. A missing key — the normal case, and
    what `seed` writes — means the page renders.
    """
    return rec.get("rendered") is not False


def page_dirs(paths) -> list:
    """Every address page directory under the given paths, sorted, deduplicated.

    A path may name one page, a street, a neighborhood, or the whole city; the
    walk is the same either way, which is what lets one command serve a
    one-line fix and a corpus-wide re-render. A `data.json` file is accepted in
    place of the directory holding it.
    """
    out = set()
    for raw in paths:
        p = Path(raw)
        if not p.is_absolute():
            p = Path.cwd() / p
        p = p.resolve()
        if p.is_file() and p.name in ("data.json", PLACE_FILE, UNIT_FILE):
            p = p.parent
        if not p.exists():
            raise SystemExit(f"render: no such path: {raw}")
        if p != ROOT and ROOT not in p.parents:
            raise SystemExit(f"render: {raw} is outside the repo")
        if (p / "data.json").is_file() or is_place_dir(p) or is_unit_dir(p):
            out.add(p)
            # A condominium building's unit pages print nothing of the
            # building but its name and address, and the building's page
            # prints their totals, so the two go together.
            out.update(f.parent for f in p.glob(f"unit-*/{UNIT_FILE}"))
        else:
            out.update(f.parent for f in p.rglob("data.json")
                       if ADDRESS_DIR.match(f.parent.name))
            # Place pages too: they are rendered from their source exactly as
            # an address page is, and a sweep over a neighborhood means both.
            out.update(f.parent for f in p.rglob(PLACE_FILE))
            out.update(f.parent for f in p.rglob(UNIT_FILE) if is_unit_dir(f.parent))
    return sorted(out)


def _render_one(page_dir: Path, dry_run: bool) -> tuple[str, str]:
    """Render one page. Returns (outcome, message): outcome is "rewritten",
    "current", "opted_out" or "failed", and message is what to print, if
    anything. A function of its own so `cmd_render` can farm it out to worker
    processes — it reads only its own page and the lazily-loaded indexes, and
    writes only its own `index.html`."""
    rel = page_dir.relative_to(ROOT).as_posix()
    try:
        place, unit = is_place_dir(page_dir), is_unit_dir(page_dir)
        rec = json.loads((page_dir / (PLACE_FILE if place else UNIT_FILE if unit
                                      else "data.json"))
                         .read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return "failed", f"  {rel}: invalid JSON: {e}"
    if not renders(rec):
        return "opted_out", ""
    try:
        out = (render_place_html(rec) if place else render_unit_html(rec) if unit
               else render_html(rec))
    except Exception as e:
        # One page the renderer can't produce must not abandon the rest of
        # the sweep. Report it, keep going, and fail the run at the end.
        return "failed", f"  {rel}: {type(e).__name__}: {e}"
    html_path = page_dir / "index.html"
    if html_path.exists() and html_path.read_text(encoding="utf-8") == out:
        return "current", ""
    if dry_run:
        return "rewritten", f"  {rel}"
    html_path.write_text(out, encoding="utf-8")
    return "rewritten", ""


def _render_many(dirs: list, dry_run: bool, jobs: int):
    """Yield `_render_one`'s result for each page, in order — across `jobs`
    worker processes when the sweep is big enough to pay for them.

    The first page renders here, before any worker starts: that loads the
    indexes the renderer reads (nearby links, districts, the map lots), so on
    Linux, where workers fork, each inherits them instead of loading its own.
    The whole city renders in about a third of the time on four cores."""
    if jobs <= 1 or len(dirs) < 200:
        for d in dirs:
            yield _render_one(d, dry_run)
        return
    import concurrent.futures
    import multiprocessing
    yield _render_one(dirs[0], dry_run)
    rest = dirs[1:]
    ctx = (multiprocessing.get_context("fork")
           if "fork" in multiprocessing.get_all_start_methods() else None)
    with concurrent.futures.ProcessPoolExecutor(jobs, mp_context=ctx) as pool:
        yield from pool.map(_render_one, rest, [dry_run] * len(rest),
                            chunksize=max(1, min(256, len(rest) // (jobs * 8))))


def cmd_render(args) -> int:
    """Rewrite `index.html` from `data.json` for every page under a path."""
    dirs = page_dirs(args.path)
    if not dirs:
        print(f"no address pages under {', '.join(args.path)}", file=sys.stderr)
        return 1

    backlog = set() if args.include_backlogged else load_render_backlog()
    counts = collections.Counter()
    held_back, todo = [], []
    for page_dir in dirs:
        rel = page_dir.relative_to(ROOT).as_posix()
        if rel in backlog:
            held_back.append(rel)
        else:
            todo.append(page_dir)
    jobs = getattr(args, "jobs", 0) or os.cpu_count() or 1
    for outcome, message in _render_many(todo, args.dry_run, jobs):
        counts[outcome] += 1
        if message:
            print(message, file=sys.stderr if outcome == "failed" else sys.stdout)
    rewritten, current = counts["rewritten"], counts["current"]
    opted_out, failed = counts["opted_out"], counts["failed"]

    verb = "would rewrite" if args.dry_run else "rewrote"
    print(f"{len(dirs)} page(s): {verb} {rewritten}, left {current} already "
          f"current, skipped {opted_out} opted out of rendering"
          + (f", held back {len(held_back)} backlogged" if held_back else "")
          + (f", FAILED on {failed}" if failed else ""))
    if held_back:
        print(f"{len(held_back)} page(s) held back — scripts/render-backlog.txt "
              f"grandfathers HTML the renderer cannot reproduce, and rendering "
              f"one overwrites prose no data.json holds. Read the diff first, "
              f"then re-run with --include-backlogged:")
        for rel in held_back[:10]:
            print(f"  {rel}")
        if len(held_back) > 10:
            print(f"  … and {len(held_back) - 10} more")
    if opted_out:
        print(f'{opted_out} page(s) carry "rendered": false and no longer track '
              f"site-wide design changes")
    return 1 if failed else 0


# Deliberately over-broad: it is cheap to review a false positive and costly to
# publish a real name, so this catches role labels, firm suffixes and titles and
# leaves the judgement to a reviewer.
NAME_HINT = re.compile(
    # DBI's intake prefixes name a person with no role label anywhere near them
    # — "one-stop:peter burns:" carries none of the words below, so the Japantown
    # run seeded two pages with a name on them before this line existed.
    r"\b(one-?stop|onestop)\b\s*[:.]?\s*[a-z]"
    r"|\b(owner|owners|attn|attention|applicant|contact|c/o|architect|architects|"
    r"engineer|engineering|contractor|contracting|tenant|landlord|purchaser|"
    # "per inspector adwin lau" and two dozen like it sat on published
    # pages because the DBI inspector is the one role this list did not
    # know, and no other pattern fires on a bare first-and-last name.
    r"inspector|inspectors|"
    r"mr|mrs|ms|dr)\b[.:]?\s+\S"
    r"|\b(inc|llc|l\.l\.c|corp|corporation|company|associates|assoc|builders|"
    r"construction|develop(ment|ers)|partners|group|realty|properties)\b"
    # A name can also arrive with no role label at all, introduced by a bare
    # preposition — "walk in cooler per jesus zapien" reached a Marina page
    # because every pattern above looks for a label the sentence never uses.
    # Two lowercase words after "per"/"by" is noisy ("per field findings") and
    # that is the right trade: this list is reviewed by a person, and a miss is
    # a name on a page.
    r"|\b(per|by)\b\s+[a-z]{2,}\s+[a-z]{2,}\b"
    r"|\b[a-z]{3,}'s\b", re.I)


def cmd_names(args) -> int:
    """List distinct permit descriptions that may carry a person or firm name.

    Review the output and add real names to scripts/permit_redactions.json.
    """
    _, inv = load_all(args)
    seen = set()
    for row in inv:
        if row["status"] != "seedable":
            continue
        for p in row["permits"]:
            d = " ".join((p.get("description") or "").split())
            if d:
                seen.add(d)
    cands = sorted(d for d in seen if NAME_HINT.search(d))
    print(f"# {len(seen)} distinct descriptions, {len(cands)} flagged for review")
    for d in cands:
        print(d)
    return 0


def cmd_seed_list(args) -> int:
    """Seed the parcels named in a manifest file, rather than a whole neighborhood.

    `seed` walks an analysis neighborhood and takes the residential parcels in
    it. That is the right default and the wrong tool for a *thematic* set — the
    buildings named in the city's public-art and privately-owned-public-open-
    space inventories are downtown offices, hotels and garages scattered across
    seven neighborhood directories. It is also the wrong tool for downtown for a
    second reason: those blocks have been re-parcelized repeatedly, so EAS often
    still carries a retired APN and the address→parcel join `seed` relies on
    silently misses. So the manifest states the parcel outright, and this
    command joins the datasets onto it.

    The manifest is a JSON array; each entry is one page:

        {"apn": "3721120", "city": "san-francisco", "area": "east-cut",
         "street_slug": "mission-street", "street_name": "MISSION",
         "street_type": "ST", "street_display": "Mission Street",
         "numbers": ["555"], "other_street_addresses": [],
         "lat": 37.7884, "lng": -122.3989, "zip": "94105",
         "eas_baseid": "…", "supervisor": "6"}

    Everything else about the split holds: a directory that already has a page
    is left alone, and the draft it writes is edited only by hand afterwards.
    """
    entries = json.loads(Path(args.manifest).read_text())
    roll_year = int(api_get(DS_ROLL, {"$select": "max(closed_roll_year)"})[0]
                    ["max_closed_roll_year"])
    apns = sorted({e["apn"] for e in entries})
    tag = re.sub(r"[^a-z0-9]+", "-", Path(args.manifest).stem.lower()).strip("-")
    roll = fetch_keyed(f"roll{roll_year}__{tag}.json", DS_ROLL, "parcel_number", apns,
                       select=ROLL_SELECT, where=f"closed_roll_year={roll_year}",
                       chunk=100, refresh=args.refresh)
    historic = fetch_keyed(f"historic__{tag}.json", DS_HISTORIC, "apn", apns,
                           select=HISTORIC_SELECT, chunk=200, refresh=args.refresh)
    districts = fetch_paged("districts.json", DS_DISTRICTS, select=DISTRICT_SELECT,
                            page=25, refresh=args.refresh)
    roll_by_apn = {r["parcel_number"]: r for r in roll}
    # A stock cooperative (2500 Steiner, the Alta Plaza Apartments) has no row
    # in the secured roll at all, in any year, so without this it can never be
    # seeded however much research names it. A manifest entry may say
    # `no_roll` once the resolver has checked that: the page is written from
    # EAS, permits, historic status and districts alone, with no assessment
    # and no roll citation, since there is no roll row to cite.
    no_roll = set()
    for e in entries:
        if e.get("no_roll") and e["apn"] not in roll_by_apn:
            roll_by_apn[e["apn"]] = {"parcel_number": e["apn"], "block": e["apn"][:4],
                                     "lot": e["apn"][4:]}
            no_roll.add(e["apn"])
    blocks = sorted({r["block"] for r in roll_by_apn.values() if r.get("block")})
    permits = fetch_keyed(f"permits__{tag}.json", DS_PERMITS, "block", blocks,
                          select=PERMIT_SELECT, chunk=1, page=1500, refresh=args.refresh)

    inv = []
    for e in entries:
        r = roll_by_apn.get(e["apn"])
        if not r:
            print(f"  no {roll_year} roll row for {e['apn']} "
                  f"({e['numbers'][0]} {e['street_display']}) — skipped", file=sys.stderr)
            continue
        row = {**e, "roll": r, "permits": []}
        # A manifest states the parcel outright, which is the point of this
        # command — but stating it is not evidence that it is a building. The
        # same verdict `seed` applies has to run here too, or a condominium
        # unit named in a report gets a page of its own, which AGENTS.md
        # forbids.
        row["status"] = classify(row)
        # A condominium unit is seeded as its building: the unit's page is
        # written as usual and then made the building's, with a page per unit
        # (`make_condo`, REFERENCE.md → Condominium buildings).
        # `classify` tests the residential class only; an office or store
        # condominium ("Office - Condominium", "Commercial Store Condo") is
        # as much a unit (988 Market Street).
        if row["status"] == "condo-unit" or (
                row["status"] == "seedable" and _is_condo(r)
                and not row.get("sole_parcel_for_address")):
            row["condo"] = True
            row["status"] = "seedable"
        # A building divided into airspace parcels that the roll does not call
        # condominiums (1155 Market Street's four office lots): the resolver
        # found them on one map lot and names them, and the building is
        # written the same way, a page per parcel.
        if e.get("building_lots"):
            row["condo"] = True
            row["status"] = "seedable"
        if row["status"] != "seedable":
            print(f"  {row['status']} for {e['apn']} "
                  f"({e['numbers'][0]} {e['street_display']}) — skipped",
                  file=sys.stderr)
            continue
        inv.append(row)
    attach_permits(inv, permits)

    written, skipped, elsewhere = 0, 0, 0
    touched: dict = collections.defaultdict(set)
    covered = existing_pages_by_apn()
    for row in inv:
        ctx = make_ctx(argparse.Namespace(
            city=row["city"], area=row["area"], retrieved=args.retrieved),
            {"roll_year": roll_year, "historic": historic, "districts": districts})
        rec = build_record(row, ctx)
        if row["apn"] in no_roll:
            rec.pop("assessment", None)
            rec["sources"] = [s for s in rec["sources"] if s["id"] != "sf-assessor-roll"]
        prior = covered.get(row["apn"])
        if prior and prior != rec["path"]:
            print(f"  {rec['path']}: parcel {row['apn']} is already documented "
                  f"at {prior} — skipped", file=sys.stderr)
            elsewhere += 1
            continue
        page_dir = ROOT / rec["path"].strip("/")
        touched[(row["city"], row["area"])].add(page_dir.parent)
        if (page_dir / "data.json").exists() or (page_dir / "index.html").exists():
            skipped += 1          # the page exists; it is a human's to edit
            continue
        page_dir.mkdir(parents=True, exist_ok=True)
        (page_dir / "data.json").write_text(
            json.dumps(rec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        if row.get("condo"):
            try:
                lots = row.get("building_lots")
                print("  " + make_condo(
                    page_dir, rec["sources"][0]["retrieved"], roll_year, lots,
                    (f"The {len(lots)} active parcels at the address's point, which "
                     f"sf-parcels files under one map lot on block {row['apn'][:4]}: "
                     f"airspace parcels of one building, lots {', '.join(lots)}."
                     if lots else None)),
                      file=sys.stderr)
            except SystemExit as e:
                (page_dir / "data.json").unlink()
                try:
                    page_dir.rmdir()
                except OSError:
                    pass
                print(f"  {e} — skipped", file=sys.stderr)
                elsewhere += 1
                continue
            rec = json.loads((page_dir / "data.json").read_text(encoding="utf-8"))
            for f in sorted(page_dir.glob(f"unit-*/{UNIT_FILE}")):
                (f.parent / "index.html").write_text(
                    render_unit_html(json.loads(f.read_text(encoding="utf-8"))),
                    encoding="utf-8")
        (page_dir / "index.html").write_text(render_html(rec), encoding="utf-8")
        written += 1

    n_streets = 0
    for (city, area), street_dirs in sorted(touched.items()):
        ctx = make_ctx(argparse.Namespace(city=city, area=area, retrieved=args.retrieved),
                       {"roll_year": roll_year, "historic": historic,
                        "districts": districts})
        for street_dir in sorted(street_dirs):
            if write_street_hub(street_dir, ctx):
                n_streets += 1
        area_dir = ROOT / city / area
        if (area_dir / "index.html").exists():
            write_neighborhood_hub(area_dir, ctx)
        else:
            print(f"  {area_dir}: no neighborhood hub yet — write one by hand",
                  file=sys.stderr)
    print(f"created {written} new page(s); left {skipped} existing page(s) untouched; "
          f"skipped {elsewhere} parcel(s) documented elsewhere; "
          f"rebuilt {n_streets} street hub(s) across {len(touched)} neighborhood(s)")
    return 0


RPD_PROPERTY_SELECT = ",".join((
    "property_id", "property_name", "propertytype", "acres", "address", "zipcode",
    "city", "ownership", "complex", "latitude", "longitude"))
RPD_FACILITY_SELECT = ",".join((
    "objectid", "facility_id", "facility_name", "facility_type", "acres", "property_id",
    "property_name", "latitude", "longitude"))


def build_place_record(e: dict, props: dict, facs: list, retrieved: str) -> dict:
    """One manifest entry -> the first draft of its `place.json`.

    The manifest states what needed judgement — which parcels a park covers
    (a spatial join, run once), which neighborhood directory it is filed
    under, which of Golden Gate Park's facilities are places a visitor goes to
    and what its heading calls them, which city addresses fall inside one.
    Everything else is read here, from the two Rec & Park inventories.
    """
    path = f"/san-francisco/{e['area']}/{e['slug']}/"
    base = "https://data.sf.gov/resource"
    q = urllib.parse.quote
    sources = []
    if e["kind"] == "park":
        p = props[e["property_id"]]
        rec = {"name": p["property_name"], "path": path, "kind": "park",
               "type": p.get("propertytype"),
               "coordinates": {"lat": round(float(p["latitude"]), 6),
                               "lng": round(float(p["longitude"]), 6)},
               "acres": round(float(p["acres"]), 2)}
        addr = (p.get("address") or "").strip()
        if addr and addr != RPD_HQ_ADDRESS:
            rec["address"] = alias_display(addr.upper())
        for key, col in (("managed_by", "ownership"), ("complex", "complex")):
            if p.get(col):
                rec[key] = p[col]
        rec["rpd_property_id"] = p["property_id"]
        sources.append({"id": "sf-rpd-properties",
                        "name": "SF Recreation and Park Department — Recreation "
                                "and Parks Properties via DataSF",
                        "query": f"{base}/{DS_RPD_PROPERTIES}.json?property_id="
                                 f"{p['property_id']}",
                        "retrieved": retrieved})
        # What the facility inventory records inside the property, less its
        # upkeep. One row per name and type; a name the inventory repeats
        # (four tennis courts, each its own polygon) is counted, not repeated.
        mine = collections.Counter(
            (re.sub(r"^GGP\d\s+", "", f.get("facility_name") or "").strip(),
             f.get("facility_type") or "")
            for f in facs if f.get("property_id") == p["property_id"]
            and f.get("facility_type") not in FACILITY_TYPES_NOT_LISTED
            and f.get("facility_name"))
        if mine:
            rec["facilities"] = [
                {"name": n, "type": t, **({"count": c} if c > 1 else {})}
                for (n, t), c in sorted(mine.items())]
            sources.append({"id": "sf-rpd-facilities",
                            "name": "SF Recreation and Park Department — Recreation "
                                    "and Parks Facilities via DataSF",
                            "query": f"{base}/{DS_RPD_FACILITIES}.json?property_id="
                                     f"{p['property_id']}",
                            "retrieved": retrieved})
    else:
        # By `objectid`, the inventory's row id: `facility_id` is not unique —
        # one id covers the Academy of Sciences and its landscaping, another
        # a hundred-odd polygons across the city (DATA-SOURCES.md).
        rows = [f for f in facs if f["objectid"] in set(e["rpd_object_ids"])]
        if len(rows) != len(e["rpd_object_ids"]):
            raise SystemExit(f"{e['slug']}: object ids missing from the inventory")
        biggest = max(rows, key=lambda f: float(f.get("acres") or 0))
        raw = {f["facility_name"] for f in rows}
        types = collections.Counter(f.get("facility_type") for f in rows)
        rec = {"name": e["name"], "path": path, "kind": "facility",
               "type": types.most_common(1)[0][0],
               "coordinates": {"lat": round(float(biggest["latitude"]), 6),
                               "lng": round(float(biggest["longitude"]), 6)}}
        # A building the inventory holds as a point has no area; say nothing
        # rather than "0 sq ft".
        acres = round(sum(float(f.get("acres") or 0) for f in rows), 2)
        if acres:
            rec["acres"] = acres
        if e.get("eas"):
            rec["street_addresses"] = [alias_display(a["address"]) for a in e["eas"]]
        if raw != {e["name"]}:
            rec["rpd_name"] = "; ".join(sorted(raw))
        rec["rpd_object_ids"] = sorted(e["rpd_object_ids"], key=int)
        # A facility is part of the park whose hub it is filed under — named
        # off that hub's own heading, as a breadcrumb is.
        rec["part_of"] = {"name": area_display(e["part_of"]), "path": e["part_of"]}
        ids = ",".join(rec["rpd_object_ids"])
        sources.append({"id": "sf-rpd-facilities",
                        "name": "SF Recreation and Park Department — Recreation "
                                "and Parks Facilities via DataSF",
                        "query": f"{base}/{DS_RPD_FACILITIES}.json?$where="
                                 f"{q(f'objectid in ({ids})')}",
                        "retrieved": retrieved})
        if e.get("eas"):
            ids = ",".join(f"'{a['eas_baseid']}'" for a in e["eas"])
            sources.append({"id": "sf-eas-addresses",
                            "name": "SF Enterprise Addressing System via DataSF",
                            "supports": "Street address",
                            "query": f"{base}/{DS_EAS}.json?$where="
                                     f"{q(f'eas_baseid in ({ids})')}",
                            "retrieved": retrieved})
    if e.get("parcels"):
        rec["parcels"] = list(e["parcels"])
        ids = ",".join(f"'{a}'" for a in e["parcels"])
        sources.append({"id": "sf-parcels",
                        "name": "SF Parcels (active and retired) via DataSF",
                        "supports": "Parcels",
                        "query": f"{base}/acdm-wktn.json?$where="
                                 f"{q(f'blklot in ({ids})')}",
                        "retrieved": retrieved})
    rec["sources"] = sources
    return rec


def cmd_places(args) -> int:
    """Write the place pages named in a manifest — create-only, like `seed-list`.

    A directory already holding a `place.json` is left alone: from its first
    draft on, a place page is edited by hand and re-rendered, exactly as an
    address page is.
    """
    entries = json.loads(Path(args.manifest).read_text())
    props = {r["property_id"]: r for r in fetch_paged(
        "rpd_properties.json", DS_RPD_PROPERTIES, select=RPD_PROPERTY_SELECT,
        refresh=args.refresh)}
    facs = fetch_paged("rpd_facilities.json", DS_RPD_FACILITIES,
                       select=RPD_FACILITY_SELECT, refresh=args.refresh)
    retrieved = args.retrieved or date.today().isoformat()
    written, skipped, areas = 0, 0, set()
    for e in entries:
        page_dir = ROOT / "san-francisco" / e["area"] / e["slug"]
        areas.add(e["area"])
        if (page_dir / PLACE_FILE).exists():
            skipped += 1
            continue
        street_like = page_dir.exists() and any(
            d.is_dir() and ADDRESS_DIR.match(d.name) for d in page_dir.iterdir())
        if street_like:
            raise SystemExit(f"{page_dir}: a street directory already has this "
                             f"name — give the place a qualified slug")
        rec = build_place_record(e, props, facs, retrieved)
        page_dir.mkdir(parents=True, exist_ok=True)
        (page_dir / PLACE_FILE).write_text(
            json.dumps(rec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        written += 1
    place_index.cache_clear()
    for d in sorted(ROOT.glob(f"san-francisco/*/*/{PLACE_FILE}")):
        rec = json.loads(d.read_text(encoding="utf-8"))
        (d.parent / "index.html").write_text(render_place_html(rec), encoding="utf-8")
    for area in sorted(areas):
        area_dir = ROOT / "san-francisco" / area
        if (area_dir / "index.md").exists():
            ctx = make_ctx(argparse.Namespace(city="san-francisco", area=area,
                                              retrieved=args.retrieved),
                           {"roll_year": None, "historic": [], "districts": []})
            write_neighborhood_hub(area_dir, ctx)
        else:
            print(f"  {area_dir}: no neighborhood hub yet — write one by hand",
                  file=sys.stderr)
    print(f"created {written} place page(s); left {skipped} existing place "
          f"page(s) untouched; relisted {len(areas)} neighborhood hub(s)")
    return 0


def cmd_districts(args) -> int:
    """Rebuild the historic-district hubs from the pages that name a district.

    A derived index, like the sitemap and the map: it holds nothing of its own
    beyond a hand-written lead, so re-running it after pages are added or
    removed is always safe and always the fix when it has gone stale.
    """
    city_dir = ROOT / args.city
    memberships = district_memberships(city_dir)
    index_dir = city_dir / DISTRICTS_DIR
    index_dir.mkdir(parents=True, exist_ok=True)

    earned, held_back, by_slug = [], 0, {}
    for name in sorted(memberships):
        if len(memberships[name]) < args.min_pages:
            held_back += 1
            continue
        slug = district_slug(name)
        if slug in by_slug:
            raise SystemExit(f"two districts share the slug '{slug}': "
                             f"{by_slug[slug]!r} and {name!r} — "
                             f"district_short_name needs to tell them apart")
        by_slug[slug] = name
        earned.append(name)

    written, skipped, listed = 0, 0, []
    for name in earned:
        members = district_members(memberships[name])
        dist_dir = index_dir / district_slug(name)
        dist_dir.mkdir(parents=True, exist_ok=True)
        if write_district_hub(dist_dir, name, members):
            written += 1
        else:
            skipped += 1
        # A hub the writer refused to touch is still a district with a page,
        # so it keeps its line on the index.
        listed.append((name,
                       merge_district_records(name, [m["record"] for m in members]),
                       len(members),
                       len({m["street_path"] for m in members}),
                       {m["area_path"] for m in members}))
    write_districts_index(index_dir, listed, held_back)

    for stale in sorted(index_dir.iterdir()):
        if stale.is_dir() and stale.name not in by_slug:
            print(f"  {stale}: no district with {args.min_pages} or more "
                  f"documented buildings maps here any more — remove it by hand",
                  file=sys.stderr)
    print(f"wrote {written} district hub(s); left {skipped} untouched "
          f"(hand-written sections); held back {held_back} district(s) under "
          f"{args.min_pages} documented building(s)")
    return 0


def cmd_hubs(args) -> int:
    ctx = make_ctx(args, {"roll_year": args.roll_year, "historic": [], "districts": []})
    area_dir = ROOT / args.city / args.area
    n = sum(1 for street_dir in sorted(area_dir.iterdir())
            if street_dir.is_dir() and write_street_hub(street_dir, ctx))
    n_streets = write_neighborhood_hub(area_dir, ctx)
    print(f"rebuilt {n} street hub(s); neighborhood hub lists {n_streets} street(s)")
    return 0


# --------------------------------------------------------------------------
# `condo` — a condominium building and its unit pages
# --------------------------------------------------------------------------
CONDO_KEYS = frozenset({"lots", "method", "building_permit_units"})

# What the building page keeps of a unit parcel's `parcel` block: the facts
# every unit of the building shares. The rest is the unit's.
CONDO_BUILDING_PARCEL_KEYS = frozenset({
    "year_built", "use", "property_class", "construction_type_code", "zoning",
    "supervisor_district", "assessor_neighborhood", "analysis_neighborhood",
    "note",
})


def _is_condo(r: dict) -> bool:
    """Any of the roll's condominium classes: "Condominium", "Condominium BMR",
    and the commercial ones that end in "Condo" ("Commercial Store Condo")."""
    return "condo" in (r.get("property_class_code_definition") or "").lower()


def _roll_street(r: dict) -> str:
    return " ".join((r.get("property_location") or "")[10:32].split())


def propose_condo_lots(rows: list, apn: str) -> tuple:
    """(lots, method): the unit parcels a condominium building is made of,
    proposed from the roll around one of them.

    The roll does not say which parcels are one building, so this reads it
    the way a person would. Every condominium parcel on the block filed
    under the same street and number is a unit of it; so is the unbroken run
    of lots either side of `apn` on the same street and with the same year
    built, which is what picks up a building whose units carry their own
    numbers (2223 and 2225 North Point Street). The method is recorded on
    the page, so a reader of `data.json` can check it.
    """
    rows = sorted(rows, key=lambda r: r["parcel_number"])
    idx = {r["parcel_number"]: i for i, r in enumerate(rows)}
    if apn not in idx:
        raise SystemExit(f"condo: parcel {apn} is not on the roll for its block")
    i = idx[apn]
    me = rows[i]
    street, number = _roll_street(me), roll_street_number(me["property_location"])
    year = me.get("year_property_built")
    same_address = {r["lot"] for r in rows if _is_condo(r) and _roll_street(r) == street
                    and roll_street_number(r.get("property_location")) == number}

    def joins(r):
        return (_is_condo(r) and _roll_street(r) == street
                and r.get("year_property_built") == year)
    lo = hi = i
    while lo > 0 and joins(rows[lo - 1]):
        lo -= 1
    while hi < len(rows) - 1 and joins(rows[hi + 1]):
        hi += 1
    run = {r["lot"] for r in rows[lo:hi + 1]}
    lots = sorted(same_address | run)
    numbers = sorted({roll_street_number(r["property_location"]) for r in rows
                      if r["lot"] in lots}, key=num_key)
    method = (f"Proposed from the {me.get('closed_roll_year')} roll for block "
              f"{me['block']}: every condominium parcel the roll files under "
              f"{number.upper()} {street}, and the unbroken run of lots beside parcel "
              f"{apn} on the same street with the same year built ({year})"
              + (f" — street numbers {', '.join(numbers)}" if len(numbers) > 1 else "")
              + f". {len(lots)} lots, {lots[0]}–{lots[-1]}.")
    return lots, method


def _norm_unit(text) -> str:
    return re.sub(r"^0+(?=[0-9A-Za-z])", "", re.sub(r"[^0-9A-Za-z/]", "", str(text or ""))).upper()


def assign_condo_permits(permits: list, units: list, building_number: str,
                         building_units: list = None) -> tuple:
    """({lot: [permit rows]}, [building permit rows]).

    DBI files a condominium building's permits under whichever unit lot it
    keeps the address on — 999 Green Street's lobby, its retaining wall and
    thirty years of street space are all on unit 1903's lot — so the lot is
    not what says whose a permit is. Its `unit` column is: a permit naming a
    unit of this building is that unit's, and a permit naming none is the
    building's. A unit the roll knows only by its own street number (2223 of
    2223–2225 North Point Street) takes the permits filed at that number.

    `building_units` are the designations DBI stamps on the building's own
    permits (`condominium.building_permit_units`). At 988 Market Street DBI
    keeps the address on unit 1M1's lot and writes "1 M1" in the `unit`
    column of everything filed there: three upper floors' fit-outs, a
    basement's, a dish on the roof. A permit carrying one of these is the
    building's, because the column no longer says whose it is.
    """
    shared = {_norm_unit(u) for u in building_units or []}
    by_unit, by_number = {}, {}
    for r in units:
        loc = r.get("property_location") or ""
        d, n = unit_designation(loc), roll_street_number(loc)
        if d:
            by_unit.setdefault(_norm_unit(d), r["lot"])
        elif n and n != building_number:
            by_number.setdefault(n, r["lot"])
    out, building, seen = collections.defaultdict(list), [], set()
    for x in permits:
        key = x.get("permit_number")
        if key in seen:
            continue
        seen.add(key)
        u = _norm_unit(f"{x.get('unit') or ''}{x.get('unit_suffix') or ''}")
        n = (x.get("street_number") or "").lstrip("0").lower()
        if u and u in shared:
            lot = None
        else:
            lot = by_unit.get(u) if u and u != "0" else by_number.get(n)
        (out[lot] if lot else building).append(x)
    return out, building


def build_unit_record(bldg: dict, r: dict, slug: str, permits: list,
                      retrieved: str, roll_year: int, own_area: bool = True) -> dict:
    bpath = bldg["path"]
    path = f"{bpath}{slug}/"
    street = page_title(bldg).split(" ", 1)[1]
    # A unit on the building's other frontage is addressed on its own street:
    # the Warfield's shop at 16 Taylor Street is not "16 Market Street".
    loc = r.get("property_location") or ""
    rname, rtype = " ".join(loc[10:30].split()), loc[30:32].strip()
    if rname and street_slug(rname, rtype) not in (None, bpath.strip("/").split("/")[-2]):
        street = street_display(rname, rtype)
    n = roll_street_number(r.get("property_location")) or bpath.strip("/").split("/")[-1]
    zip_tail = bldg["address"].split(",", 1)[1].strip()
    rec = {
        "address": f"{n.upper()} {street}, {zip_tail}",
        "path": path,
    }
    unit = unit_designation(r.get("property_location"))
    if unit:
        rec["unit"] = unit
    rec.update({"apn": r["parcel_number"], "block": r["block"], "lot": r["lot"]})
    p = {}
    for key, field in (("building_area_sqft", "property_area"), ("rooms", "number_of_rooms"),
                       ("bedrooms", "number_of_bedrooms"), ("bathrooms", "number_of_bathrooms"),
                       ("basement_area_sqft", "basement_area")):
        v = num(r.get(field))
        if v and (own_area or key != "building_area_sqft"):
            p[key] = v
    if p:
        rec["parcel"] = p
    a = {"roll_year": roll_year}
    for key in ("assessed_land_value", "assessed_improvement_value", "assessed_fixtures_value"):
        v = num(r.get(key))
        if v:
            a[key] = v
    if r.get("current_sales_date"):
        a["last_sale_date"] = ymd(r["current_sales_date"])
    rec["assessment"] = a
    entries = sorted((permit_entry(x, path) for x in permits),
                     key=lambda x: (x.get("filed") or ""), reverse=True)
    rec["permits"], summary = trim_permits(entries)
    if summary:
        rec["permit_summary"] = summary
    rec["sources"] = [
        {"id": "sf-assessor-roll",
         "name": (f"SF Office of the Assessor-Recorder via DataSF "
                  f"({roll_year} secured roll)"),
         "query": (f"https://data.sfgov.org/resource/{DS_ROLL}.json?parcel_number="
                   f"{r['parcel_number']}&$order=closed_roll_year%20DESC&$limit=1"),
         "retrieved": retrieved},
        {"id": "sf-building-permits",
         "name": "SF Dept. of Building Inspection via DataSF",
         "query": (f"https://data.sfgov.org/resource/{DS_PERMITS}.json?block={r['block']}&"
                   + (f"unit={urllib.parse.quote(unit)}" if unit else f"street_number={n}")),
         "retrieved": retrieved},
    ]
    return rec


def condo_building_record(bldg: dict, rows: list, lots: list, method: str,
                          retrieved: str, roll_year: int, permits: list) -> dict:
    """The building's `data.json` once its unit parcels are its units: what
    was one flat's — the APN, the assessment, the permits, the floor area —
    comes off it, and what is the stack's goes on."""
    rec = {k: v for k, v in bldg.items()
           if k not in ("apn", "lot", "assessment", "permits", "permit_summary",
                        "permits_omitted")}
    units = [r for r in rows if r["lot"] in lots]
    p = {k: v for k, v in (bldg.get("parcel") or {}).items()
         if k in CONDO_BUILDING_PARCEL_KEYS or k == "units"}
    # No storey count: a unit parcel's is the unit's, and the roll gives 999
    # Green Street's thirty-two floors as two.
    p["units"] = len(lots)
    # The class and use are the stack's, not the lead unit's: most of 16
    # Jessie Street's are flats, its lead lot a shop. The class the building
    # page names is the plain one: "Condominium BMR" is a unit's, and never
    # printed (see the section comment above). A commercial condominium keeps
    # its own ("Commercial Store Condo").
    for key, col in (("property_class", "property_class_code_definition"),
                     ("use", "use_definition")):
        common = collections.Counter(r.get(col) for r in units if r.get(col)).most_common(1)
        if common and key in p:
            p[key] = common[0][0]
    if (p.get("property_class") or "Condominium").startswith("Condominium"):
        p["property_class"] = "Condominium"
    rec["parcel"] = p
    rec["condominium"] = {"lots": lots, "method": method}
    shared = (bldg.get("condominium") or {}).get("building_permit_units")
    if shared:
        rec["condominium"]["building_permit_units"] = shared
    entries = sorted((permit_entry(x, rec["path"]) for x in permits),
                     key=lambda x: (x.get("filed") or ""), reverse=True)
    rec["permits"], summary = trim_permits(entries)
    if summary:
        rec["permit_summary"] = summary
    years = collections.Counter(r.get("year_property_built") for r in units
                                if r.get("year_property_built"))
    unknowns = [u for u in rec.get("unknowns") or []
                if not u.startswith("The roll gives this building's units")]
    if len(years) > 1:
        parts = ", ".join(f"{n} of them {y}" for y, n in sorted(years.items()))
        unknowns.append(f"The roll gives this building's units more than one year "
                        f"built: {parts}.")
    if unknowns:
        rec["unknowns"] = unknowns
    elif "unknowns" in rec:
        del rec["unknowns"]
    # The key order a seeded page has: identity, the parcel, the timeline,
    # then the sources and whatever research added after them.
    order = [k for k in rec if k not in ("condominium", "permits", "permit_summary")]
    at = order.index("parcel") + 1 if "parcel" in order else len(order)
    order[at:at] = ["condominium"]
    at = order.index("sources") if "sources" in order else len(order)
    order[at:at] = [k for k in ("permits", "permit_summary") if k in rec]
    rec = {k: rec[k] for k in order}
    block = bldg["block"]
    # A hand-written query for the stack, from before the building had its
    # units, says what the block query below now says.
    rec["sources"] = [s for s in rec.get("sources") or []
                      if s.get("id") != "sf-assessor-roll-building"]
    for s in rec["sources"]:
        if s.get("id") == "sf-assessor-roll":
            s["name"] = (f"SF Office of the Assessor-Recorder via DataSF "
                         f"({roll_year} secured roll, every parcel on block {block})")
            s["query"] = (f"https://data.sfgov.org/resource/{DS_ROLL}.json?block={block}"
                          f"&closed_roll_year={roll_year}")
            s["retrieved"] = retrieved
        elif s.get("id") == "sf-building-permits":
            s["query"] = f"https://data.sfgov.org/resource/{DS_PERMITS}.json?block={block}"
            s["retrieved"] = retrieved
    return rec


def retired_lot_permits(block: str, units: list, live_lots: set) -> list:
    """Permits DBI still files under a lot the block no longer has, at one of
    the building's own addresses.

    A condominium map retires the lot the building stood on, and DBI leaves
    every permit issued before the map on it: the Warfield's first twenty-five
    years of records are on lot 007 of block 0342, which the roll dropped when
    lots 018–040 replaced it. Asking only for the unit lots loses them. Same
    block, same street and number, and a lot not on this year's roll: a
    neighbour's permits are on a lot the roll still has.
    """
    def key(number, name):
        return ((number or "").lstrip("0").lower(),
                " ".join(unpad(t) for t in (name or "").upper().split()))
    addresses = set()
    for r in units:
        loc = r.get("property_location") or ""
        name = " ".join(loc[10:30].split())
        for n in (roll_street_number(loc), loc[0:4].lstrip("0")):
            if n and name:
                addresses.add(key(n, name))
    if not addresses:
        return []
    numbers = sorted({n for n, _ in addresses})
    rows = api_get(DS_PERMITS, {
        "$where": f"block='{block}' AND street_number in ({_quote_list(numbers)})",
        "$select": PERMIT_SELECT, "$limit": 50000})
    return [x for x in rows
            if (x.get("lot") or "").upper() not in live_lots
            and key(x.get("street_number"), x.get("street_name")) in addresses]


def make_condo(page_dir: Path, retrieved: str, roll_year: int,
               lots: list = None, method: str = None,
               building_units: list = None) -> str:
    """Make the building page in `page_dir` a condominium building with a
    unit page per lot; returns a one-line report.

    The page's `data.json` is either one unit parcel's page, as `seed` or
    `seed-list` writes it (the lots are then proposed from its APN), or a
    building already converted (its recorded lots are kept and every unit is
    refreshed). `lots` replaces either.
    """
    data_path = page_dir / "data.json"
    bldg = json.loads(data_path.read_text(encoding="utf-8"))
    block = bldg.get("block")
    if not block:
        raise SystemExit(f"condo: {page_dir} records no block")
    rows = api_get(DS_ROLL, {"$where": f"block='{block}' AND closed_roll_year='{roll_year}'",
                             "$select": ROLL_SELECT, "$limit": 5000})
    rows = [r for r in rows if r.get("lot")]
    if lots:
        lots = sorted(x.strip().upper() for x in lots if x.strip())
        method = method or (f"Lots {', '.join(lots)} on block {block}, as given by hand "
                            f"(`seed_pages.py condo --lots`).")
    elif bldg.get("condominium"):
        lots = bldg["condominium"]["lots"]
        method = bldg["condominium"].get("method")
    else:
        if not bldg.get("apn"):
            raise SystemExit(f"condo: {page_dir} records no parcel to start from; pass --lots")
        lots, method = propose_condo_lots(rows, bldg["apn"])
    by_lot = {r["lot"]: r for r in rows}
    missing = [lot for lot in lots if lot not in by_lot]
    if missing:
        raise SystemExit(f"condo: lot(s) {', '.join(missing)} not on the "
                         f"{roll_year} roll for block {block}")
    units = [by_lot[lot] for lot in lots]
    # One building, one page: a unit already documented under another page
    # means the proposal has run into a neighbouring building, or this one is
    # already paged at another of its numbers.
    here = "/" + page_dir.relative_to(ROOT).as_posix() + "/"
    covered = existing_pages_by_apn()
    clash = sorted({covered[r["parcel_number"]] for r in units
                    if covered.get(r["parcel_number"], here) != here})
    if clash:
        raise SystemExit(f"condo: {here} would take in parcels already documented at "
                         f"{', '.join(clash)} — pass --lots, or file the fact there")
    permits = []
    for i in range(0, len(lots), 100):
        chunk = lots[i:i + 100]
        permits += api_get(DS_PERMITS, {
            "$where": f"block='{block}' AND lot in ({_quote_list(chunk)})",
            "$select": PERMIT_SELECT, "$limit": 50000})
    number = bldg["path"].strip("/").split("/")[-1]
    if building_units is not None:
        shared = sorted({_norm_unit(u) for u in building_units if u.strip()})
        bldg["condominium"] = dict(bldg.get("condominium") or {})
        bldg["condominium"].pop("building_permit_units", None)
        if shared:
            bldg["condominium"]["building_permit_units"] = shared
    shared = (bldg.get("condominium") or {}).get("building_permit_units")
    by_permit_lot, own = assign_condo_permits(permits, units, number, shared)
    seen = {x.get("permit_number") for x in permits}
    for x in retired_lot_permits(block, units, set(by_lot)):
        if x.get("permit_number") not in seen:
            seen.add(x.get("permit_number"))
            own.append(x)
            permits.append(x)
    slugs = unit_slugs(units, number)
    # The roll sometimes states the building's floor area on every unit:
    # each of 988 Market Street's twenty-two office lots carries 39,438 sq ft.
    # A figure every unit shares is not any unit's, and summing it would
    # state the building twenty-two times over.
    areas = [num(r.get("property_area")) for r in units if num(r.get("property_area"))]
    own_area = not (len(areas) >= 3 and len(set(areas)) == 1)
    new = condo_building_record(bldg, rows, lots, method, retrieved, roll_year, own)
    data_path.write_text(json.dumps(new, indent=2, ensure_ascii=False) + "\n",
                         encoding="utf-8")
    keep = set(slugs.values())
    for old in page_dir.glob(f"unit-*/{UNIT_FILE}"):
        if old.parent.name not in keep:
            old.unlink()
            (old.parent / "index.html").unlink(missing_ok=True)
            try:
                old.parent.rmdir()
            except OSError:
                pass
    for r in units:
        urec = build_unit_record(new, r, slugs[r["lot"]], by_permit_lot.get(r["lot"], []),
                                 retrieved, roll_year, own_area)
        udir = page_dir / slugs[r["lot"]]
        udir.mkdir(exist_ok=True)
        (udir / UNIT_FILE).write_text(json.dumps(urec, indent=2, ensure_ascii=False) + "\n",
                                      encoding="utf-8")
    return f"{new['path']}: {len(units)} unit page(s), {len(permits)} permit row(s)"


def cmd_condo(args) -> int:
    """Turn a building page whose parcel is one condominium unit into the
    building's page, with a sub-page for each of its units (`make_condo`)."""
    retrieved = args.retrieved or datetime.now(PACIFIC).date().isoformat()
    lots = args.lots.split(",") if args.lots else None
    for raw in args.path:
        page_dir = (Path.cwd() / raw).resolve()
        if page_dir.name == "data.json":
            page_dir = page_dir.parent
        print(make_condo(page_dir, retrieved, args.roll_year, lots, args.method,
                         args.building_permit_units.split(",")
                         if args.building_permit_units is not None else None))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def common(p, neighborhood_required=True):
        p.add_argument("--neighborhood", required=neighborhood_required,
                       help="EAS/Planning analysis neighborhood, e.g. 'Castro/Upper Market'")
        p.add_argument("--city", default="san-francisco")
        p.add_argument("--area", default="castro")
        p.add_argument("--retrieved", default=None,
                       help="retrieval date to record in sources (default: today)")

    p = sub.add_parser("fetch", help="cache the DataSF datasets for a neighborhood")
    common(p)
    p.add_argument("--refresh", action="store_true")
    p.set_defaults(fn=cmd_fetch)

    p = sub.add_parser("plan", help="classify parcels without writing anything")
    common(p)
    p.add_argument("--refresh", action="store_true")
    p.set_defaults(fn=cmd_plan)

    p = sub.add_parser("seed", help="write data.json + index.html for every seedable parcel")
    common(p)
    p.add_argument("--refresh", action="store_true")
    p.add_argument("--street", action="append", help="limit to a street slug (repeatable)")
    p.add_argument("--skip-street", action="append",
                   help="exclude a street slug, e.g. one filed under another "
                        "neighborhood directory (repeatable)")
    p.set_defaults(fn=cmd_seed)

    p = sub.add_parser("seed-list",
                       help="write pages for the parcels named in a manifest file")
    p.add_argument("--manifest", required=True,
                   help="JSON array of parcel entries; see cmd_seed_list")
    p.add_argument("--retrieved", default=None,
                   help="retrieval date to record in sources (default: today)")
    p.add_argument("--refresh", action="store_true")
    p.set_defaults(fn=cmd_seed_list)

    p = sub.add_parser("render",
                       help="re-render index.html from data.json, in place")
    p.add_argument("path", nargs="+",
                   help="a page, a street, a neighborhood, or the whole city — "
                        "every address page beneath it is re-rendered")
    p.add_argument("--dry-run", action="store_true",
                   help="list the pages that would change without writing them")
    p.add_argument("--include-backlogged", action="store_true",
                   help="also render the pages scripts/render-backlog.txt "
                        "grandfathers, overwriting hand-written HTML the "
                        "renderer cannot reproduce (issue #147's sweep)")
    p.add_argument("--jobs", type=int, default=0,
                   help="worker processes (default: one per CPU; 1 renders "
                        "in this process, as before)")
    p.set_defaults(fn=cmd_render)

    p = sub.add_parser("condo",
                       help="make a page whose parcel is one condominium unit "
                            "into its building's page, with a page per unit")
    p.add_argument("path", nargs="+", help="the building's page directory")
    p.add_argument("--lots", help="comma-separated lots on the page's block, "
                                  "replacing the proposed or recorded list")
    p.add_argument("--method", help="with --lots: how the list was established")
    p.add_argument("--building-permit-units",
                   help="comma-separated unit designations DBI stamps on the "
                        "building's own permits (988 Market Street's '1M1'); "
                        "permits carrying one stay on the building. Recorded "
                        "on the page; pass '' to clear")
    p.add_argument("--roll-year", type=int, default=2025)
    p.add_argument("--retrieved", default=None,
                   help="retrieval date to record in sources (default: today)")
    p.set_defaults(fn=cmd_condo)

    p = sub.add_parser("names", help="list permit descriptions that may name a person or firm")
    common(p)
    p.add_argument("--refresh", action="store_true")
    p.set_defaults(fn=cmd_names)

    p = sub.add_parser("hubs", help="rebuild street hub pages from the pages beneath them")
    common(p, neighborhood_required=False)
    p.add_argument("--roll-year", type=int, default=2025)
    p.set_defaults(fn=cmd_hubs)

    p = sub.add_parser("boundaries",
                       help="fetch each neighborhood's official boundary into its hub.json")
    p.add_argument("--city", default="san-francisco")
    p.add_argument("--area", action="append",
                   help="limit to a neighborhood directory (repeatable)")
    p.add_argument("--retrieved", default=None,
                   help="retrieval date to record (default: today)")
    p.set_defaults(fn=cmd_boundaries)

    p = sub.add_parser("lots",
                       help="refresh shared/map/ — the homepage map's neighborhoods, "
                            "streets and lots, from DataSF")
    p.add_argument("--retrieved", default=None,
                   help="retrieval date to record (default: today)")
    p.set_defaults(fn=cmd_lots)

    p = sub.add_parser("restrooms",
                       help="refresh shared/map/restrooms.json — the homepage map's "
                            "public restrooms, from DataSF")
    p.add_argument("--retrieved", default=None,
                   help="retrieval date to record (default: today)")
    p.set_defaults(fn=cmd_restrooms)

    p = sub.add_parser("city-map",
                       help="write the map of every neighborhood's boundary into "
                            "the city page (the hubs' own overviews are added by "
                            "build_site.py --stage and --serve, never committed)")
    p.add_argument("--city", default="san-francisco")
    p.set_defaults(fn=cmd_city_map)

    p = sub.add_parser("places",
                       help="write place pages (parks, plazas, places in a park) "
                            "from a manifest")
    p.add_argument("--manifest", required=True)
    p.add_argument("--retrieved", default=None,
                   help="retrieval date for the sources (default: today)")
    p.add_argument("--refresh", action="store_true", help="ignore the cache")
    p.set_defaults(fn=cmd_places)

    p = sub.add_parser("districts",
                       help="rebuild the historic-district hub pages from the "
                            "address pages that name a district")
    p.add_argument("--city", default="san-francisco")
    p.add_argument("--min-pages", type=int, default=DISTRICT_MIN_PAGES,
                   help="a district with fewer documented buildings gets no page")
    p.set_defaults(fn=cmd_districts)

    args = ap.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
