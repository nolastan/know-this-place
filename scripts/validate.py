#!/usr/bin/env python3
"""Contract checks for Know This Place pages.

Bespoke page bodies are the point of this site; this script only enforces the
minimal shared contract described in shared/AGENTS.md. Stdlib only.

The one check with teeth beyond that contract is **render parity**: an address
page's `index.html` must be exactly what `seed_pages.render_html` produces from
its `data.json`. `data.json` is the single source of truth and `index.html` is
its build artifact, so a hand edit to the HTML is a second source of truth by
definition — this check is what makes that impossible rather than something the
repo periodically discovers. A page opts out with `"rendered": false`, which is
counted and printed on every run.

Run from anywhere: python3 scripts/validate.py
                   python3 scripts/validate.py --prune-render-backlog
"""
import collections
import html
import itertools
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
# The renderer *is* the contract for an address page's index.html, so the
# checker has to be able to run it. Both scripts are stdlib-only siblings and
# seed_pages does no network on import. Importing it would otherwise write
# `scripts/__pycache__/` into the working tree; the bytecode is gitignored, but
# a check that reads the repo should not leave files in it either way.
sys.dont_write_bytecode = True
import seed_pages  # noqa: E402
import build_sitemap  # noqa: E402  — which pages the sitemap leaves out
from seed_pages import ADDRESS_DIR  # noqa: E402  — an address dir: 123, 123a

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "shared" / "site-config.json").read_text())
SITE = CONFIG["site_url"].rstrip("/")
REPO = CONFIG["repo_url"].rstrip("/")

# Site icons, on every page for the same reason the stylesheet is: they are
# shared chrome, not page content. `shared/icon.svg` is the source of truth for
# the mark; favicon.ico and apple-touch-icon.png are derived from it.
ICON_LINKS = (
    '<link rel="icon" href="/favicon.ico" sizes="32x32">',
    '<link rel="icon" href="/shared/icon.svg" type="image/svg+xml">',
    '<link rel="apple-touch-icon" href="/apple-touch-icon.png">',
    '<link rel="manifest" href="/shared/site.webmanifest">',
)

errors: list[str] = []

# Counted, not errors. `opted_out` is pages whose data.json says
# `"rendered": false`; `backlogged` is pages the renderer can't yet reproduce
# that render-backlog.txt grandfathers; `backlog_stale` is entries in that file
# that no longer need to be there.
opted_out: list[str] = []
backlogged: list[str] = []
backlog_stale: list[str] = []

# Filled in as the address pages are read, and checked once at the end:
# district name -> the pages that say they stand inside it. Gathering it here
# rather than re-walking the tree costs nothing — every data.json is already
# parsed for the parity check.
district_pages: dict = collections.defaultdict(set)


def err(path: Path, msg: str) -> None:
    errors.append(f"{path.relative_to(ROOT)}: {msg}")


# See the file's own header for what it is and why it can only shrink. Read
# through seed_pages so the checker that excuses these pages from parity and
# the renderer that refuses to overwrite them agree on the list by construction.
BACKLOG_PATH = seed_pages.RENDER_BACKLOG_PATH
BACKLOG = seed_pages.load_render_backlog()


def forwarding(html: str) -> bool:
    """Whether an address page is a stub forwarding to a park's page."""
    return seed_pages.FORWARD_MARK in html[:600]


def check_html(html_path: Path, html: str, is_address: bool) -> None:
    rel_dir = "/" + html_path.parent.relative_to(ROOT).as_posix() + "/"
    if html_path.parent == ROOT:
        rel_dir = "/"

    # A committed hub's <head> is only patched, never rebuilt, so a merge that
    # left its markers in one is carried forward by every build after it.
    if re.search(r"^(?:<{7}|={7}|>{7})(?: |$)", html, re.M):
        err(html_path, "carries unresolved merge-conflict markers")
    # Hashed on a built page, unhashed on a committed one — the stage step
    # stamps the hash into those (seed_pages.CSS_SOURCE_LINK).
    if seed_pages.CSS_LINK not in html and seed_pages.CSS_SOURCE_LINK not in html:
        err(html_path, "missing the shared stylesheet link")
    for link in ICON_LINKS:
        if link not in html:
            err(html_path, f"missing a shared icon link: {link}")
    if '<script type="module" src="/shared/site.js"></script>' not in html:
        err(html_path, "missing the shared enhancement script (/shared/site.js)")
    # Enhancement layer only: no page-level or inline scripts beyond the shared
    # module and the JSON-LD data block. Guards the content-stays-in-HTML rule.
    #
    # The homepage is the one deliberate exception: it is a map, not a content
    # page, so it carries MapLibre GL JS and its own init script. Nothing under
    # san-francisco/ may do this — a page whose facts render only in JS is
    # invisible to search, which is the whole point of the rule.
    if rel_dir != "/":
        for m in re.finditer(r"<script\b([^>]*)>", html):
            attrs = m.group(1)
            is_shared = 'src="/shared/site.js"' in attrs
            is_jsonld = 'type="application/ld+json"' in attrs
            if not (is_shared or is_jsonld):
                err(html_path, "unexpected <script> — JS lives only in /shared/site.js "
                               "(content must stay in the HTML)")
    if f'<link rel="canonical" href="{SITE}{rel_dir}">' not in html:
        err(html_path, f'canonical link missing or wrong (expected {SITE}{rel_dir})')
    if '<meta name="description"' not in html:
        err(html_path, "missing meta description")
    if "<title>" not in html or "<title></title>" in html:
        err(html_path, "missing or empty <title>")
    if rel_dir != "/" and 'class="breadcrumb"' not in html:
        err(html_path, "missing breadcrumb nav")
    if 'class="site-footer"' not in html:
        err(html_path, "missing site footer")
    elif 'class="land-ack"' not in html:
        err(html_path, "footer missing the land acknowledgement")

    if is_address:
        # One page, one timeline. Splitting the permits off from the historical
        # record gave a reader two rails that each restarted the clock; they are
        # one sequence of things that happened here, so they share one `.vtl`.
        rails = len(re.findall(r'<ol class="vtl"', html))
        if rails > 1:
            err(html_path, f"{rails} timelines — an address page has one `.vtl` "
                           "holding every dated entry, oldest first (AGENTS.md)")
        if "application/ld+json" not in html:
            err(html_path, "address page missing JSON-LD structured data")
        if f"{REPO}/issues/new" not in html or "page=" not in html:
            err(html_path, "address page missing prefilled feedback link")
        if "google.com/maps/embed" in html and "streetview?key=&" in html:
            err(html_path, "street view iframe has an empty API key")


# Cache for check_internal_links: a resolved target path -> does it exist.
# The sweep resolves ~185,000 hrefs across the site and they collapse onto far
# fewer targets (every street hub links the same neighborhood, every address
# page the same stylesheet), so the stat calls are the part worth not repeating.
_link_targets: dict = {}


def check_internal_links(html_path: Path, html_text: str) -> None:
    """Every internal href on a page must resolve to a file on disk.

    The one failure mode of generated cross-linking: a hub lists a building
    whose page was never created, or a page moves and the index that points at
    it isn't rebuilt. Both render as a live link to a 404, which nothing else
    here would notice. Same contract as the sitemap and addresses.geojson
    checks above — these lists are derived, so a failure means re-running the
    script that builds the index (`seed_pages.py hubs` for a hub's list), not
    hand-editing the HTML.

    Both href forms on the site are resolved: absolute ("/san-francisco/…/",
    what a breadcrumb and a cross-reference use) and relative ("2262/", what a
    hub's list of children uses). A directory href must hold an index.html; an
    href naming a file must be that file.
    """
    for raw in re.findall(r'href="([^"]*)"', html_text):
        href = html.unescape(raw).split("#")[0].split("?")[0]
        # Off-site (http:, mailto:, //cdn…) and pure fragments aren't ours.
        if not href or href.startswith("//") or ":" in href.split("/")[0]:
            continue
        base = ROOT if href.startswith("/") else html_path.parent
        target = Path(os.path.normpath(base / href.lstrip("/")))
        if not target.suffix:
            target = target / "index.html"
        rel = os.path.relpath(target, ROOT)
        if rel.startswith(".."):
            # Enough "../" to climb past the repo root. Whatever it finds on
            # this disk, the deployed site has nothing above ROOT to serve.
            err(html_path, f"internal link '{raw}' resolves outside the site root")
            continue
        if target not in _link_targets:
            _link_targets[target] = target.exists()
        if not _link_targets[target]:
            err(html_path, f"dangling internal link '{raw}' — nothing at {rel}")


def check_render_parity(page_dir: Path, data: dict, on_disk: str) -> None:
    """`index.html` must be exactly what the renderer produces from `data.json`.

    This is the check that makes the two files structurally incapable of
    drifting. `data.json` is the single source of truth (AGENTS.md ground rule
    1) and `index.html` is its build artifact, so there is exactly one correct
    HTML for a given `data.json` and `seed_pages.py render` writes it. A page
    edited by hand fails here, and the fix is always the same: put the change
    in `data.json` and re-render.

    Two pages are exempt, for two different reasons:

    - `"rendered": false` — a deliberate, permanent opt-out for a page whose
      HTML a person maintains. Counted and reported on every run, because an
      opted-out page silently stops tracking site-wide design changes.
    - a page listed in `render-backlog.txt` — drift that predates this check,
      grandfathered until the sweep reaches it. That list only shrinks.
    """
    rel = page_dir.relative_to(ROOT).as_posix()
    rendered = data.get("rendered")
    if rendered is not None and not isinstance(rendered, bool):
        err(page_dir / "data.json",
            '"rendered" must be a boolean — only `false` opts a page out of '
            "rendering; leave the key out otherwise")
        return
    if not seed_pages.renders(data):
        opted_out.append(rel)
        if rel in BACKLOG:
            backlog_stale.append(rel)
        return

    try:
        expected = seed_pages.render_html(data)
    except Exception as e:
        if rel in BACKLOG:
            backlogged.append(rel)
            return
        err(page_dir / "data.json",
            f"the renderer cannot produce this page ({type(e).__name__}: {e}) "
            f"— fix seed_pages.py, or the data it chokes on")
        return

    if on_disk == expected:
        if rel in BACKLOG:
            backlog_stale.append(rel)
        return
    if rel in BACKLOG:
        backlogged.append(rel)
        return
    err(page_dir / "index.html",
        "does not match what the renderer produces from data.json — index.html "
        "is a build artifact, not a source file. Put the change in data.json "
        f"and run: python3 scripts/seed_pages.py render {rel}")


def check_address_dir(page_dir: Path, on_disk: str) -> None:
    for required in ("index.html", "data.json"):
        if not (page_dir / required).exists():
            err(page_dir / required, "required file missing")

    # data.json is the single source of truth for an address page; prose lives
    # in its "narrative" field. A stray index.md is the old duplicate surface
    # and must not come back.
    if (page_dir / "index.md").exists():
        err(page_dir / "index.md",
            "address pages have no index.md — put prose in data.json's "
            '"narrative" field (see AGENTS.md)')

    data_path = page_dir / "data.json"
    if not data_path.exists():
        return
    try:
        data = json.loads(data_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        err(data_path, f"invalid JSON: {e}")
        return

    unknown = sorted(set(data) - seed_pages.ADDRESS_TOP_LEVEL_KEYS)
    if unknown:
        err(data_path, f"unrecognised top-level key(s): {', '.join(unknown)} — "
                       "either it's a synonym of a key already in "
                       "seed_pages.ADDRESS_TOP_LEVEL_KEYS (migrate to that "
                       "spelling) or a new key the renderer needs to learn "
                       "(add it there once it renders something)")

    # `parcel` and `building` get the same closed vocabulary, because the check
    # above stopping at the top level is how thirty pages came to hold twelve
    # sub-keys nothing read. A sub-key drifts more quietly than a top-level
    # one: the block around it renders, so the page looks finished while the
    # fact in it is invisible.
    for block, allowed in (("parcel", seed_pages.PARCEL_KEYS),
                           ("building", seed_pages.BUILDING_KEYS)):
        val = data.get(block)
        if not isinstance(val, dict):
            continue
        unknown = sorted(set(val) - allowed)
        if unknown:
            err(data_path,
                f'unrecognised "{block}" key(s): {", ".join(unknown)} — '
                f"either it's a synonym of a key already in "
                f"seed_pages.{block.upper()}_KEYS (migrate to that spelling), "
                f"a fact that belongs under another block (the roll's assessed "
                f"values and sale date are `assessment`'s; a dated fact is "
                f"`historical_record`'s), or a new key the renderer needs to "
                f"learn (add it there once it renders something)")

    # `businesses` names trading names and nothing else: a closed vocabulary
    # keeps an owner's name from arriving under a key nobody reviewed, and each
    # entry cites a source the page lists.
    source_ids = {s.get("id") for s in data.get("sources") or []}
    for b in data.get("businesses") or []:
        unknown = sorted(set(b) - seed_pages.BUSINESS_KEYS)
        if unknown:
            err(data_path, f'unrecognised "businesses" key(s): {", ".join(unknown)}')
        if b.get("source") not in source_ids:
            err(data_path, f'business {b.get("name")!r} cites {b.get("source")!r}, '
                           "which is not in sources")

    check_photo(data_path, data)

    if not data.get("address"):
        err(data_path, 'missing "address"')
    sources = data.get("sources")
    if not isinstance(sources, list) or not sources:
        err(data_path, '"sources" must be a non-empty list — every page cites its data')
    else:
        for i, s in enumerate(sources):
            for key in ("id", "retrieved"):
                if not isinstance(s, dict) or not s.get(key):
                    err(data_path, f'sources[{i}] missing "{key}"')

    # A parcel that is wholly a place is listed on its district hub as the
    # place (`seed_pages.district_members`): its address page only forwards.
    place = seed_pages.parcel_place(data) if seed_pages.districts_named(data) else None
    for name in seed_pages.districts_named(data):
        district_pages[name].add(place[0] if place else
                                 "/" + page_dir.relative_to(ROOT).as_posix() + "/")

    check_narrative(data_path, data)
    check_condominium(page_dir, data)
    check_render_parity(page_dir, data, on_disk)


def check_photo(src: Path, data: dict) -> None:
    """A page's `photo`: the closed vocabulary, the file it names on disk, and
    the attribution its license asks for. The renderer falls back to Street
    View when the file is missing, so without this a photo deleted by mistake
    would vanish from the page with nothing to say so."""
    photo = data.get("photo")
    if photo is None:
        return
    if not isinstance(photo, dict):
        err(src, '"photo" must be an object')
        return
    unknown = sorted(set(photo) - seed_pages.PHOTO_KEYS)
    if unknown:
        err(src, f'unrecognised "photo" key(s): {", ".join(unknown)} — see '
                 f"seed_pages.PHOTO_KEYS")
    # The site's own photo owes nobody a credit; a contributed photo was taken
    # for this site, so there is no page to link.
    if photo.get("own"):
        required = ("file", "retrieved")
    elif photo.get("contributed"):
        required = ("file", "license", "retrieved")
    else:
        required = ("file", "license", "source_url", "retrieved")
    for key in required:
        if not photo.get(key):
            err(src, f'photo missing "{key}" — a photo is shown only with its credit')
    path = src.parent / photo["file"] if photo.get("file") else None
    if path and not path.is_file():
        err(src, f'photo file {photo["file"]!r} is not beside the page')
    elif path:
        check_photo_size(src, photo, path)
    lic = (photo.get("license") or "").lower()
    if lic.startswith("cc by") and not photo.get("author"):
        err(src, f'photo is {photo["license"]}, which requires the author be credited')


def jpeg_size(path: Path) -> tuple[int, int] | None:
    """A JPEG's (width, height), read from its start-of-frame marker — no
    image library, per the no-dependencies rule. None if it isn't a JPEG."""
    b = path.read_bytes()
    if b[:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 <= len(b) and b[i] == 0xFF:
        marker, length = b[i + 1], int.from_bytes(b[i + 2:i + 4], "big")
        if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
            return int.from_bytes(b[i + 7:i + 9], "big"), int.from_bytes(b[i + 5:i + 7], "big")
        i += 2 + length
    return None


PHOTO_MAX_SIDE = 1280


def check_photo_size(src: Path, photo: dict, path: Path) -> None:
    """The frame takes the photo's shape from `width` and `height` (site.css,
    `.media img[width][height]`), so they must be the file's own — a portrait
    declared 1280×960 would be squashed into a landscape box. The shape is the
    photograph's own, uncropped, so any is allowed within sane bounds; the
    long side is at most 1280px, the largest place a picture shows at 2x."""
    w, h = photo.get("width"), photo.get("height")
    if not (isinstance(w, int) and isinstance(h, int) and w > 0 and h > 0):
        err(src, 'photo needs "width" and "height" in pixels — the frame is drawn from them')
        return
    real = jpeg_size(path)
    if real and real != (w, h):
        err(src, f"photo says {w}×{h} but {photo['file']} is {real[0]}×{real[1]}")
    if max(w, h) > PHOTO_MAX_SIDE:
        err(src, f"photo is {w}×{h}: scale it so the long side is at most {PHOTO_MAX_SIDE}px")
    if not 1 / 2 <= w / h <= 3:
        err(src, f"photo is {w}×{h}: a shape beyond 1:2 or 3:1 is a strip, not a picture of the building")


def check_place_dir(page_dir: Path, on_disk: str) -> None:
    """A place page: the fifth page type, rendered from `place.json`.

    The same contract as an address page, read off its own source file: a
    closed vocabulary, a non-empty `sources`, a `path` that is where the file
    is, and render parity — `index.html` is exactly what
    `seed_pages.render_place_html` makes of `place.json`.
    """
    src = page_dir / seed_pages.PLACE_FILE
    try:
        data = json.loads(src.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        err(src, f"invalid JSON: {e}")
        return
    unknown = sorted(set(data) - seed_pages.PLACE_KEYS)
    if unknown:
        err(src, f"unrecognised key(s): {', '.join(unknown)} — see "
                 f"seed_pages.PLACE_KEYS")
    for key in ("name", "path", "coordinates"):
        if not data.get(key):
            err(src, f'missing "{key}"')
    here = "/" + page_dir.relative_to(ROOT).as_posix() + "/"
    if data.get("path") and data["path"] != here:
        err(src, f'"path" is {data["path"]!r} but the page is at {here!r}')
    sources = data.get("sources")
    if not isinstance(sources, list) or not sources:
        err(src, '"sources" must be a non-empty list — every page cites its data')
    else:
        for i, s_ in enumerate(sources):
            for key in ("id", "retrieved"):
                if not isinstance(s_, dict) or not s_.get(key):
                    err(src, f'sources[{i}] missing "{key}"')
    check_photo(src, data)
    check_narrative(src, data)
    try:
        expected = seed_pages.render_place_html(data)
    except Exception as e:
        err(src, f"the renderer cannot produce this page ({type(e).__name__}: {e})")
        return
    if on_disk != expected:
        rel = page_dir.relative_to(ROOT).as_posix()
        err(page_dir / "index.html",
            "does not match what the renderer produces from place.json — put the "
            f"change in place.json and run: python3 scripts/seed_pages.py render {rel}")


def check_condominium(page_dir: Path, data: dict) -> None:
    """A condominium building's `condominium` block, and its unit pages.

    The lots are the building's: the judgement of which unit parcels are one
    building is recorded there with its method, and every lot has exactly one
    unit page beneath the building, and every unit page a lot.
    """
    src = page_dir / "data.json"
    condo = data.get("condominium")
    if condo is None:
        if any(page_dir.glob(f"unit-*/{seed_pages.UNIT_FILE}")):
            err(src, "has unit pages beneath it but no `condominium` block")
        return
    if not isinstance(condo, dict):
        err(src, '"condominium" must be an object')
        return
    unknown = sorted(set(condo) - seed_pages.CONDO_KEYS)
    if unknown:
        err(src, f'unrecognised "condominium" key(s): {", ".join(unknown)}')
    lots = condo.get("lots")
    if not isinstance(lots, list) or not lots:
        err(src, '"condominium.lots" must be a non-empty list')
        return
    if not condo.get("method"):
        err(src, '"condominium.method" must say how the lots were established')
    if data.get("apn") or data.get("lot"):
        err(src, "a condominium building has no APN or lot of its own — "
                 "each unit's is on its unit page")
    if data.get("assessment"):
        err(src, "a condominium building's assessment is its units' sum, read "
                 "off the unit pages — drop `assessment`")
    have = {}
    for f in sorted(page_dir.glob(f"unit-*/{seed_pages.UNIT_FILE}")):
        try:
            have.setdefault(json.loads(f.read_text(encoding="utf-8")).get("lot"),
                            []).append(f.parent.name)
        except json.JSONDecodeError:
            pass  # check_unit_dir reports it
    for lot in lots:
        if lot not in have:
            err(src, f"lot {lot} has no unit page — run: python3 "
                     f"scripts/seed_pages.py condo {page_dir.relative_to(ROOT)}")
        elif len(have[lot]) > 1:
            err(src, f"lot {lot} has {len(have[lot])} unit pages: {', '.join(have[lot])}")
    for lot in sorted(set(have) - set(lots), key=str):
        err(src, f"unit page(s) {', '.join(have[lot])} are lot {lot}, which "
                 f"`condominium.lots` does not list")


def check_unit_dir(page_dir: Path, on_disk: str) -> None:
    """A condominium unit's page, rendered from `unit.json` and its
    building's `data.json`: a closed vocabulary, nothing that is the
    building's, and render parity."""
    src = page_dir / seed_pages.UNIT_FILE
    if not src.exists():
        err(src, "required file missing")
        return
    if not (page_dir.parent / "data.json").exists():
        err(src, "a unit page sits directly beneath its building's page")
        return
    try:
        data = json.loads(src.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        err(src, f"invalid JSON: {e}")
        return
    unknown = sorted(set(data) - seed_pages.UNIT_KEYS)
    if unknown:
        err(src, f"unrecognised key(s): {', '.join(unknown)} — see "
                 f"seed_pages.UNIT_KEYS; what is true of the whole building "
                 f"belongs in its data.json")
    unknown = sorted(set(data.get("parcel") or {}) - seed_pages.UNIT_PARCEL_KEYS)
    if unknown:
        err(src, f'unrecognised "parcel" key(s): {", ".join(unknown)} — see '
                 f"seed_pages.UNIT_PARCEL_KEYS")
    for key in ("address", "path", "apn", "lot"):
        if not data.get(key):
            err(src, f'missing "{key}"')
    here = "/" + page_dir.relative_to(ROOT).as_posix() + "/"
    if data.get("path") and data["path"] != here:
        err(src, f'"path" is {data["path"]!r} but the page is at {here!r}')
    sources = data.get("sources")
    if not isinstance(sources, list) or not sources:
        err(src, '"sources" must be a non-empty list — every page cites its data')
    else:
        for i, s_ in enumerate(sources):
            for key in ("id", "retrieved"):
                if not isinstance(s_, dict) or not s_.get(key):
                    err(src, f'sources[{i}] missing "{key}"')
    if not seed_pages.renders(data):
        opted_out.append(page_dir.relative_to(ROOT).as_posix())
        return
    try:
        expected = seed_pages.render_unit_html(data)
    except Exception as e:
        err(src, f"the renderer cannot produce this page ({type(e).__name__}: {e})")
        return
    if on_disk != expected:
        rel = page_dir.relative_to(ROOT).as_posix()
        err(page_dir / "index.html",
            "does not match what the renderer produces from unit.json — put the "
            f"change in unit.json and run: python3 scripts/seed_pages.py render {rel}")


def check_hub_lists_places(dir_path: Path) -> None:
    """Every place page filed under a neighborhood is on that neighborhood's hub.

    `check_hub_covers_children` for the other kind of child: the hub's
    "Parks and public spaces" list is generated from the place pages beneath
    it (`seed_pages.write_neighborhood_hub`), so a place missing from it means
    the hub was not rebuilt.
    """
    html_path = dir_path / "index.html"
    places = sorted(d.name for d in dir_path.iterdir()
                    if d.is_dir() and seed_pages.is_place_dir(d))
    if not places or not html_path.exists():
        return
    listed = {href.rstrip("/") for href in hub_html_items(html_path.read_text(encoding="utf-8"))}
    missing = [p for p in places if p not in listed]
    if missing:
        err(html_path, f"{len(missing)} place page(s) beneath this hub are not in "
                       f"its list ({', '.join(missing)}) — rebuild with "
                       f"scripts/seed_pages.py hubs")


def hub_md_items(text: str) -> dict:
    """href -> hook text for each '- [label](href) — hook' bullet in a hub's index.md.

    A bullet's hook may wrap onto indented continuation lines; those are
    folded back into one string so they compare against index.html's
    single-line rendering of the same hook.
    """
    items: dict = {}
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        m = re.match(r"^- \[[^\]]+\]\(([^)]+)\)\s+—\s+(.+)$", lines[i])
        if not m:
            i += 1
            continue
        href, hook = m.group(1), [m.group(2).strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|- )", lines[i]):
            hook.append(lines[i].strip())
            i += 1
        items[href] = " ".join(hook)
    return items


def hub_html_items(text: str) -> dict:
    """href -> hook text for each hub list <li> in index.html."""
    return {m.group(1): html.unescape(re.sub(r"\s+", " ", m.group(2))).strip()
            for m in re.finditer(
                # A named building's link leads with its type glyph.
                r'<a href="([^"]+)">(?:<i [^>]*></i>)?[^<]*</a><br>\s*'
                r'<span class="hook">(.+?)</span>',
                text, re.S)}


def street_hub_hook_overrides(dir_path: Path) -> dict:
    """slug -> data.json["hook"], for each child address page that has one set by hand.

    Only *explicit* overrides are collected — `hook_for`'s computed default
    (used when a page has no "hook" key) is deliberately not reproduced here.
    That default has changed before as `building_type` grew new cases (see its
    "residential" fallback history) and will again; a hub snapshot made before
    such a change is expected to read differently from a fresh one — that's
    the same "fixed by hand on affected pages, not retroactively" rule
    AGENTS.md states for address pages, applied to hubs. An explicit hook
    override is different: a human wrote it as this building's one true line,
    so every rendering of it must agree.

    A directory with at least one data.json child is a street hub; one with
    none (a neighborhood or city hub, whose children are street/neighborhood
    dirs with no data.json of their own) is not.
    """
    out = {}
    for d in sorted(dir_path.iterdir()):
        data_path = d / "data.json"
        if not (d.is_dir() and data_path.exists()):
            continue
        try:
            rec = json.loads(data_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            continue  # invalid JSON is reported by the page's own checks
        if rec.get("hook"):
            out[d.name] = rec["hook"]
    return out


def check_hub_covers_children(dir_path: Path) -> None:
    """Every page beneath a street hub must be listed in that hub's index.html.

    `check_hub_sync` is the same contract read the other way: it compares a
    hub's list against a per-child override, which catches a list that
    drifted from that override but not a list that is stale everywhere. That
    is the case here — a page seeded under a street after the hub was last
    built is in the sitemap and reachable by URL, yet a reader browsing the
    street never sees it. AGENTS.md's directory contract makes the hub the way
    in ("Hub pages ... list and link what's beneath them. Keep them current
    when adding pages"), so an unlisted page is a broken site, not a cosmetic
    gap — the mirror of a hub link that points at a page which isn't there.

    Only street hubs are checked: a directory with at least one data.json
    child, per `street_hub_hook_overrides`. A hub whose own index.md carries
    hand-written sections is rebuilt like any other — `write_street_hub`
    carries those sections through — so the list is always generated.

    The list lives only in index.html (#151: it's generated wholesale from
    these same children on every rebuild, so index.md doesn't also carry it).
    """
    html_path = dir_path / "index.html"
    if not html_path.exists():
        return
    children = sorted(d.name for d in dir_path.iterdir()
                      if d.is_dir() and (d / "data.json").exists())
    if not children:
        return  # a neighborhood or city hub; its children are hubs, not pages
    listed = {href.rstrip("/") for href in hub_html_items(html_path.read_text(encoding="utf-8"))}
    missing = [c for c in children if c not in listed]
    if missing:
        err(html_path, f"{len(missing)} page(s) beneath this hub are not in its "
                       f"list ({', '.join(missing)}) — a reader browsing the "
                       f"street can't reach them; rebuild with "
                       f"scripts/seed_pages.py hubs")


def check_hub_sync(dir_path: Path) -> None:
    """A hub page's index.md and index.html must agree on hand-written content.

    A neighborhood hub keeps its street list in both files (`write_neighborhood_hub`
    preserves a hand-written street hook by reading it back out of index.md), so
    those two files must show the same list — divergence means a hand edit
    landed in only one of them. index.md is the source of truth (AGENTS.md: a
    hub's "prose lives in its index.md"); the fix is always to edit index.md and
    regenerate index.html from it (`seed_pages.py hubs`), never the reverse.

    A street, historic-district or district-index hub carries no such list in
    index.md at all (#151: `write_street_hub` / `write_district_hub` /
    `write_districts_index` generate it wholesale from their children on every
    rebuild, so it isn't duplicated into index.md). There index.md has nothing
    to compare, but AGENTS.md's rule that a hand-written data.json["hook"]
    "always wins over a generated one" (`seed_pages.hook_for`) still has to
    hold, so index.html is checked against that override directly — see
    `street_hub_hook_overrides`.
    """
    md_path, html_path = dir_path / "index.md", dir_path / "index.html"
    if not (md_path.exists() and html_path.exists()):
        return
    md_items = hub_md_items(md_path.read_text(encoding="utf-8"))
    html_items = hub_html_items(html_path.read_text(encoding="utf-8"))
    if not md_items and not html_items:
        return

    overrides = street_hub_hook_overrides(dir_path)

    if not md_items:
        # No list in index.md by design (see docstring) — just check the one
        # thing that can still diverge: an explicit child override.
        for slug, override in overrides.items():
            html_hook = html_items.get(f"{slug}/")
            if html_hook is not None and html_hook != override:
                err(html_path, f"'{slug}' hook (\"{html_hook}\") doesn't match "
                               f"{slug}/data.json's hand-written \"hook\" "
                               f"(\"{override}\") — regenerate with "
                               f"scripts/seed_pages.py hubs")
        return

    for href in sorted(set(md_items) | set(html_items)):
        md_hook, html_hook = md_items.get(href), html_items.get(href)
        override = overrides.get(href.rstrip("/"))
        if md_hook is None:
            err(html_path, f"'{href}' appears in index.html but not index.md — "
                           f"index.md is the source of truth; add it there")
        elif html_hook is None:
            err(html_path, f"'{href}' is in index.md but missing from index.html — "
                           f"regenerate with scripts/seed_pages.py hubs")
        elif md_hook != html_hook:
            err(html_path, f"'{href}' hook differs between index.md and index.html "
                           f"— index.md is the source of truth; fix it there and "
                           f"regenerate index.html with scripts/seed_pages.py hubs")
        elif override and md_hook != override:
            err(md_path, f"'{href}' hook (\"{md_hook}\") doesn't match "
                         f"{href}data.json's hand-written \"hook\" (\"{override}\") — "
                         f"that override is the source of truth for this entry; "
                         f"regenerate with scripts/seed_pages.py hubs")


def check_redirects(content: Path) -> None:
    """Every moved URL in `redirects.json` forwards to a page that exists, and
    no longer has a page of its own.

    The deploy writes a forwarding stub at each old URL (`build_site.stage`),
    and only where nothing else is: a page put back at an old URL would win
    silently, and a target that moves again would forward to a 404.
    """
    path = content / "redirects.json"
    if not path.exists():
        return
    for old, new in json.loads(path.read_text(encoding="utf-8")).items():
        if not (ROOT / new.strip("/") / "index.html").exists():
            err(path, f"{old} forwards to {new}, which has no page — point it "
                      f"at the page's current URL")
        if (ROOT / old.strip("/") / "index.html").exists():
            err(path, f"{old} is listed as moved but still has a page — drop "
                      f"the entry or the page")


def check_district_hubs() -> None:
    """Every district hub lists every page inside it, and no hub outlives its district.

    `check_hub_covers_children` read one level up. A district hub is derived
    from the pages that name the district, exactly as the sitemap and the map
    index are derived from the tree — so a hub whose list has gone stale is
    invisible to everything else here, and the fix is always to re-run the
    generator rather than to edit a list by hand.

    The list is read off index.html, not index.md: a district hub's list (and
    the districts index's) carries no hand content, so it lives only in
    index.html (#151) — see the note in `write_district_hub`.

    A district under `DISTRICT_MIN_PAGES` has no hub by design and is not
    checked; see `seed_pages.DISTRICT_MIN_PAGES` for why that floor exists.
    """
    hubs = ROOT / "san-francisco" / seed_pages.DISTRICTS_DIR
    if not hubs.exists():
        return
    earned = {seed_pages.district_slug(name): (name, paths)
              for name, paths in district_pages.items()
              if len(paths) >= seed_pages.DISTRICT_MIN_PAGES}

    for slug, (name, paths) in sorted(earned.items()):
        html_path = hubs / slug / "index.html"
        if not html_path.exists():
            err(hubs / slug, f"{len(paths)} page(s) stand in the {name}, which has "
                             f"no hub — run scripts/seed_pages.py districts")
            continue
        listed = set(hub_html_items(html_path.read_text(encoding="utf-8")))
        missing = sorted(paths - listed)
        if missing:
            err(html_path, f"{len(missing)} page(s) in this district are not in its "
                           f"list (starting {missing[0]}) — a reader browsing the "
                           f"district can't reach them; run "
                           f"scripts/seed_pages.py districts")

    for hub_dir in sorted(hubs.iterdir()):
        if hub_dir.is_dir() and hub_dir.name not in earned:
            err(hub_dir / "index.html",
                f"no district with {seed_pages.DISTRICT_MIN_PAGES} or more "
                f"documented buildings maps here any more — delete the directory")

    index_html = hubs / "index.html"
    if index_html.exists():
        listed = {h.rstrip("/") for h in hub_html_items(index_html.read_text(encoding="utf-8"))}
        absent = sorted(set(earned) - listed)
        if absent:
            err(index_html, f"{len(absent)} district(s) with a hub are not on this "
                            f"index ({', '.join(absent[:5])}) — run "
                            f"scripts/seed_pages.py districts")


def check_narrative(data_path: Path, data: dict) -> None:
    """Light shape check for the narrative field (all prose lives here)."""
    narrative = data.get("narrative")
    if narrative is None:
        return  # optional — a page may be all data and no prose
    if not isinstance(narrative, dict):
        err(data_path, '"narrative" must be an object')
        return
    if "lead" in narrative and not isinstance(narrative["lead"], str):
        err(data_path, '"narrative.lead" must be a string')
    sections = narrative.get("sections")
    if sections is not None:
        if not isinstance(sections, list):
            err(data_path, '"narrative.sections" must be a list')
        else:
            for i, s in enumerate(sections):
                if not isinstance(s, dict) or not s.get("heading") or not s.get("body"):
                    err(data_path, f'narrative.sections[{i}] needs "heading" and "body"')


def check_room_decisions() -> None:
    """Every recorded room-number decision still applies to the page it names.

    scripts/permit_room_decisions.json is a person's reading of a permit
    sentence the rewrite rule cannot settle (#273). It is only worth what it
    still describes: if DBI revises a description, or the page moves, or the
    permit drops off the trimmed list, the decision becomes a claim about text
    that no longer exists and the sentence needs reading again. So each entry
    is checked against the committed page — a "rewrite" must have landed, a
    "keep" must still be there to keep.
    """
    path = ROOT / "scripts" / "permit_room_decisions.json"
    if not path.exists():
        return
    try:
        entries = json.loads(path.read_text(encoding="utf-8")).get("decisions", [])
    except json.JSONDecodeError as e:
        err(path, f"invalid JSON: {e}")
        return
    for e in entries:
        page = ROOT / str(e.get("path", "")).strip("/")
        data_path = page / "data.json"
        if not data_path.exists():
            err(path, f'decision for permit {e.get("permit")} names '
                      f'{e.get("path")}, which has no data.json')
            continue
        data = json.loads(data_path.read_text(encoding="utf-8"))
        hit = [x for x in data.get("permits", [])
               if str(x.get("number")) == str(e.get("permit"))]
        if not hit:
            err(data_path, f'permit {e.get("permit")} is recorded in '
                           f'permit_room_decisions.json but is not on this page')
            continue
        desc = hit[0].get("description") or ""
        if e.get("verdict") == "rewrite":
            if e["new"] not in desc:
                err(data_path, f'permit {e["permit"]}: permit_room_decisions.json '
                               f'rewrites this description to contain {e["new"]!r}, '
                               f'and it does not. Re-render the page')
        elif e.get("verdict") == "keep":
            # The designator the decision left alone has to still be there. It
            # is recorded as the reader saw it, which for a long list is an
            # abbreviation ("rooms 715/709/713/711/707/607/..."), so the check
            # is on its first run of characters rather than the whole string.
            stem = str(e.get("text", "")).split(",")[0].split("...")[0].strip()
            if stem and stem not in desc:
                err(data_path, f'permit {e["permit"]}: permit_room_decisions.json '
                               f'keeps {stem!r} in this description, and it is '
                               f'no longer there — read the sentence again')
        else:
            err(path, f'permit {e.get("permit")}: verdict must be '
                      f'"rewrite" or "keep"')


def check_days_label() -> None:
    """`seed_pages.days_label` over every one of the 127 possible day sets.

    The only check here that tests a function rather than a file, and it earns
    the exception: the opening-hours label is generated prose on a published
    page, it is read by somebody deciding whether to walk over, and a merchant
    refresh can put any of the 127 sets through it at any time — so the sets
    that reach a page today are not the ones that will. #349 shipped six pages
    printing "Thu, Mon, Tue" before anyone looked.

    The check does not hold a table of expected strings, which would only
    restate the renderer. It asserts the two properties the label has to have,
    derived from the set rather than from the code that formats it:

    * it names every day of the set, once, and no day outside it; and
    * it reads forward through the week. A label may fall backwards exactly
      once, at Sunday→Monday, and only for a set holding both — the wrap
      "Sa,Su,Mo" → "Sat–Mon" is written for. Any other backwards step is the
      mid-week start this check exists to catch.
    """
    src = ROOT / "scripts" / "seed_pages.py"
    short = {name: i for i, name in enumerate(seed_pages.DAY_SHORT)}
    for n in range(1, 8):
        for combo in itertools.combinations(range(7), n):
            days = set(combo)
            label = seed_pages.days_label(days)
            if n == 7:
                if label != "Daily":
                    err(src, f"days_label(whole week) is {label!r}, not 'Daily'")
                continue
            # Expand the label back into day indices. A run prints as
            # "Mon–Thu" and may itself cross Sunday, so it is walked forward
            # around the week rather than sliced.
            seq = []
            for part in label.split(", "):
                ends = [short.get(x) for x in part.split("–")]
                if any(e is None for e in ends):
                    err(src, f"days_label({sorted(days)}) = {label!r}, "
                                   f"which has no day name in {part!r}")
                    seq = None
                    break
                first, last = ends[0], ends[-1]
                seq.append(first)
                while seq[-1] != last:
                    seq.append((seq[-1] + 1) % 7)
            if seq is None:
                continue
            if sorted(seq) != sorted(days) or len(set(seq)) != len(seq):
                err(src, f"days_label({sorted(days)}) = {label!r}, which "
                               f"names {sorted(seq)} — a day is dropped, "
                               f"repeated, or invented")
                continue
            falls = [k for k in range(len(seq) - 1) if seq[k + 1] < seq[k]]
            wraps = 6 in days and 0 in days
            if len(falls) > 1 or (falls and not (wraps and seq[falls[0]] == 6)):
                err(src, f"days_label({sorted(days)}) = {label!r}, which "
                               f"runs backwards through the week — the label "
                               f"starts mid-week instead of on Monday (#349)")


def check_build_is_complete(content: Path) -> None:
    """Every source that should have produced a page, produced one.

    The HTML is not committed, so a page that fails to build does not show up
    as a diff — it shows up as a hole in the deploy, and nothing else here
    would notice: every other check walks the `index.html` files that exist.
    Two sources say a page is owed. An address directory's `data.json` is one.
    A hub's `index.md` is the other, and it is the one that catches the real
    failure mode: `seed_pages.py hubs` refuses to rebuild a hub that has grown
    a hand-written section it doesn't know how to preserve, so a hub like that
    needs its `index.html` committed alongside the exemption — see
    `.gitignore`. Without this check, adding a section to a hub would quietly
    delete it from the site.
    """
    if not content.exists():
        return
    owed = [f.parent for f in sorted(content.rglob("data.json"))
            if ADDRESS_DIR.match(f.parent.name)]
    owed += [f.parent for f in sorted(content.rglob(seed_pages.PLACE_FILE))]
    owed += [f.parent for f in sorted(content.rglob(seed_pages.UNIT_FILE))]
    owed += [f.parent for f in sorted(content.rglob("index.md"))]
    for page_dir in owed:
        if not (page_dir / "index.html").exists():
            err(page_dir, "no index.html — the build produced no page here. "
                          "Run python3 scripts/build_site.py; if the build "
                          "skips this hub because it carries a hand-written "
                          "section, its index.html has to be committed and "
                          "exempted in .gitignore")


def check_news_card_photos() -> None:
    """A homepage news card shows the building's photo where its page has one.

    The news grid is hand maintained (news/PIPELINE.md), so a card is written
    once, with whatever picture the page had that day; a photo added later
    would otherwise leave the card on Street View while the page and the map
    show the photo. The error prints the card's picture block to paste in."""
    home = ROOT / "index.html"
    if not home.exists():
        return
    page = home.read_text(encoding="utf-8")
    cards = seed_pages.homepage_news_cards(page)
    if "news-cards" in page and not cards:
        err(home, "the homepage has a news grid but no card could be read from "
                  "it — seed_pages.HOME_NEWS_GRID no longer matches the markup, "
                  "so no address page shows its news strip")
    for li in cards:
        link = re.search(r'<a href="(/[^"]*)">', li)
        if not link:
            continue
        data_path = ROOT / link[1].strip("/") / "data.json"
        try:
            rec = json.loads(data_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        rec.setdefault("path", link[1])
        photo = seed_pages.page_photo(rec)
        if photo and f'src="{rec["path"]}{photo["file"]}"' not in li:
            label = re.search(r'<ktp-streetview [^>]*label="([^"]*)"', li)
            block = seed_pages.facade_media(
                rec, html.unescape(label[1]) if label else seed_pages.hero_lines(rec)[0],
                "media", "        ", caption=False)
            err(home, f"the news card for {link[1]} shows Street View, but the "
                      f"page has a photo — replace its <ktp-streetview> with:\n{block}")


def check_page(html_path: Path, content: Path) -> None:
    """Every per-page check, for one `index.html`."""
    text = html_path.read_text(encoding="utf-8")
    is_address = bool(ADDRESS_DIR.match(html_path.parent.name))
    # The address of a parcel that is wholly one park forwards to the
    # park's page (`seed_pages.forward_html`): a stub, not a page, so it
    # owes the page contract nothing — only render parity, below.
    if is_address and forwarding(text):
        check_address_dir(html_path.parent, text)
        return
    check_html(html_path, text, is_address)
    check_internal_links(html_path, text)
    if is_address:
        check_address_dir(html_path.parent, text)
    elif seed_pages.UNIT_DIR.match(html_path.parent.name):
        check_unit_dir(html_path.parent, text)
    elif seed_pages.is_place_dir(html_path.parent):
        check_place_dir(html_path.parent, text)
    elif html_path.parent != content:
        # The city-level index (san-francisco/index.md) has no generator
        # counterpart — write_neighborhood_hub/write_street_hub only cover
        # neighborhood and street hubs — so there is no "regenerate
        # index.html from index.md" fix to point someone at here. It's
        # hand-authored prose in both files; keeping them in sync is a
        # content edit, not a build-contract check.
        check_hub_sync(html_path.parent)
        check_hub_covers_children(html_path.parent)
        check_hub_lists_places(html_path.parent)


def _check_page_isolated(html_path: Path, content: Path) -> tuple:
    """`check_page` in a worker process: start from empty findings, and hand
    back what this page added, for `main` to merge in page order."""
    for found in (errors, opted_out, backlogged, backlog_stale, district_pages):
        found.clear()
    check_page(html_path, content)
    return (list(errors), list(opted_out), list(backlogged), list(backlog_stale),
            {name: set(paths) for name, paths in district_pages.items()})


def check_pages(html_pages: list, content: Path) -> None:
    """Run `check_page` over every page, across one worker per CPU.

    Most of the time is the render-parity check, which renders every page a
    second time, so this is the build's render again and splits the same way.
    The first page runs here, before the workers fork, so they inherit the
    renderer's loaded indexes rather than each loading its own. Findings come
    back in page order, so the report reads exactly as a serial run's does.
    KTP_VALIDATE_JOBS=1 runs it all in this process."""
    jobs = int(os.environ.get("KTP_VALIDATE_JOBS") or os.cpu_count() or 1)
    if jobs <= 1 or len(html_pages) < 200:
        for html_path in html_pages:
            check_page(html_path, content)
        return
    import concurrent.futures
    import multiprocessing
    check_page(html_pages[0], content)
    rest = html_pages[1:]
    ctx = (multiprocessing.get_context("fork")
           if "fork" in multiprocessing.get_all_start_methods() else None)
    mine = (list(errors), list(opted_out), list(backlogged), list(backlog_stale),
            {name: set(paths) for name, paths in district_pages.items()})
    results = []
    with concurrent.futures.ProcessPoolExecutor(jobs, mp_context=ctx) as pool:
        results = list(pool.map(_check_page_isolated, rest,
                                [content] * len(rest),
                                chunksize=max(1, min(256, len(rest) // (jobs * 8)))))
    for found in (errors, opted_out, backlogged, backlog_stale, district_pages):
        found.clear()
    for e, o, b, st, d in [mine] + results:
        errors.extend(e)
        opted_out.extend(o)
        backlogged.extend(b)
        backlog_stale.extend(st)
        for name, paths in d.items():
            district_pages[name] |= paths


def check_hub_thumbs(content: Path) -> None:
    """Every hub photo has the thumbnail the city page lists it with, cut to
    size, and the city page shows the hubs' current photos. Both are built by
    commands this checks the output of, so each error names its fix."""
    tw, th = seed_pages.HUB_THUMB_SIZE
    for hub_json in sorted(content.glob("*/hub.json")):
        photo = json.loads(hub_json.read_text(encoding="utf-8")).get("photo")
        if not photo or not (hub_json.parent / photo["file"]).exists():
            continue
        thumb = hub_json.parent / seed_pages.HUB_THUMB
        if not thumb.exists():
            err(thumb, "hub photo has no thumbnail — run scripts/hub_thumbs.py "
                       "and scripts/seed_pages.py city-map")
        elif jpeg_size(thumb) != (tw, th):
            err(thumb, f"thumbnail is {jpeg_size(thumb)}, not {tw}x{th} — "
                       f"run scripts/hub_thumbs.py --all")
    city = content / "index.html"
    if city.exists():
        text = city.read_text(encoding="utf-8")
        if seed_pages.city_list_thumbs(content, text) != text:
            err(city, "the neighborhood thumbnails or photo credits are stale — "
                      "run scripts/seed_pages.py city-map --city san-francisco")


def check_no_pending_photos() -> None:
    """Fail while `pending/` exists. Know This Photo holds a photo taken in a
    city the site has no pages for yet under `pending/<city>/…`, on a draft
    `travel/<city>-<timestamp>` PR, until someone builds its page and moves the
    photo onto it (REFERENCE.md → photo). This check is what makes that draft
    unmergeable as it stands."""
    pending = ROOT / "pending"
    if not pending.exists():
        return
    held = sorted(p.parent.relative_to(pending).as_posix() for p in pending.rglob("pending.json"))
    err(pending, f"{len(held)} travel photo(s) still held here, starting "
                 f"{held[0] if held else '(none)'} — build their pages and move the photos "
                 "onto them, then delete pending/ (REFERENCE.md → photo, travel photos)")


def main() -> int:
    content = ROOT / "san-francisco"
    check_no_pending_photos()
    check_build_is_complete(content)
    check_room_decisions()
    check_days_label()
    check_news_card_photos()
    html_pages = [ROOT / "index.html"] if (ROOT / "index.html").exists() else []
    html_pages += sorted(content.rglob("index.html")) if content.exists() else []

    check_pages(html_pages, content)

    check_district_hubs()
    check_redirects(content)
    check_hub_thumbs(content)

    # The icon links every page carries have to resolve to something.
    for icon in ("favicon.ico", "apple-touch-icon.png", "shared/icon.svg",
                 "shared/icon-192.png", "shared/icon-512.png",
                 "shared/site.webmanifest"):
        if not (ROOT / icon).exists():
            err(ROOT / icon, "site icon missing — every page links to it")

    # Every page should be reachable through the sitemap once one exists.
    # sitemap.xml is an index now, so the URLs live one level down, in the
    # per-neighborhood children it points at; a page missing from all of them
    # is a page Google is never told about.
    sitemap = ROOT / "sitemap.xml"
    if sitemap.exists():
        index_text = sitemap.read_text(encoding="utf-8")
        children = [ROOT / rel.lstrip("/") for rel in
                    re.findall(rf"<loc>{re.escape(SITE)}(/\S+?\.xml)</loc>", index_text)]
        listed = set()
        for child in children:
            if not child.exists():
                err(child, "listed in sitemap.xml but missing — "
                           "run scripts/build_sitemap.py")
                continue
            listed |= set(re.findall(rf"<loc>{re.escape(SITE)}(\S*?)</loc>",
                                     child.read_text(encoding="utf-8")))
        for html_path in html_pages:
            rel_dir = "/" + html_path.parent.relative_to(ROOT).as_posix() + "/"
            if html_path.parent == ROOT:
                rel_dir = "/"
            if rel_dir in listed or build_sitemap.left_out(html_path.parent):
                continue
            if not forwarding(html_path.read_text(encoding="utf-8")):
                err(html_path, "not in the sitemap — run scripts/build_sitemap.py")
        # And nothing in the sitemap that has stopped existing: a submitted
        # URL that 404s is a crawl error Search Console reports against the
        # sitemap it came from, which is the report this split exists to make
        # readable. One error, not one per URL — the fix is the same command.
        gone = sorted(u for u in listed
                      if u != "/" and not (ROOT / u.strip("/") / "index.html").exists())
        if gone:
            err(sitemap, f"{len(gone)} sitemap URL(s) no longer exist, starting "
                         f"{gone[0]} — run scripts/build_sitemap.py")

    # And every address and place should be a dot on the homepage map. Same
    # contract as the sitemap: the index is derived, so a new page just means
    # re-running the script that builds it.
    geojson = ROOT / "shared" / "addresses.geojson"
    if geojson.exists():
        try:
            mapped = {
                f.get("properties", {}).get("p")
                for f in json.loads(geojson.read_text(encoding="utf-8"))["features"]
            }
        except (json.JSONDecodeError, KeyError, TypeError) as e:
            err(geojson, f"invalid GeoJSON — run scripts/build_map_index.py ({e})")
            mapped = None
        if mapped is not None:
            for html_path in html_pages:
                if not (ADDRESS_DIR.match(html_path.parent.name)
                        or (html_path.parent / seed_pages.PLACE_FILE).exists()):
                    continue
                rel_dir = "/" + html_path.parent.relative_to(ROOT).as_posix() + "/"
                if rel_dir not in mapped and not forwarding(
                        html_path.read_text(encoding="utf-8")):
                    err(html_path, "not in shared/addresses.geojson — "
                                   "run scripts/build_map_index.py")

    # And every address should have its neighbors in the link index. Same
    # contract again — but this one is checked in both directions, because a
    # path in the index that no longer exists becomes a dangling link the
    # moment the renderer starts printing them.
    nearby = ROOT / "shared" / "nearby.json"
    if nearby.exists():
        try:
            indexed = json.loads(nearby.read_text(encoding="utf-8"))["paths"]
        except (json.JSONDecodeError, KeyError, TypeError) as e:
            err(nearby, f"invalid link index — run scripts/build_link_index.py ({e})")
            indexed = None
        if indexed is not None:
            known = set(indexed)
            for html_path in html_pages:
                if not ADDRESS_DIR.match(html_path.parent.name):
                    continue
                rel_dir = "/" + html_path.parent.relative_to(ROOT).as_posix() + "/"
                if rel_dir not in known:
                    err(html_path, "not in shared/nearby.json — "
                                   "run scripts/build_link_index.py")
            # Reported as one error, not one per stale entry: a neighborhood
            # moved or removed would otherwise print hundreds of lines that all
            # have the same one-command fix.
            gone = [q for q in indexed
                    if not (ROOT / q.strip("/") / "index.html").exists()]
            if gone:
                err(nearby, f"{len(gone)} indexed page(s) no longer exist, "
                            f"starting {gone[0]} — run scripts/build_link_index.py")

    # And every address should have a line in the corpus index. Same contract
    # again, both directions — this is the file a corpus-wide question is
    # meant to be answered from instead of walking every directory, so a page
    # missing from it or a line outlasting its page defeats the point.
    corpus = ROOT / "corpus.jsonl"
    if corpus.exists():
        indexed_paths = set()
        corpus_error = None
        for lineno, line in enumerate(corpus.read_text(encoding="utf-8").splitlines(), 1):
            try:
                indexed_paths.add(json.loads(line)["path"])
            except (json.JSONDecodeError, KeyError, TypeError) as e:
                corpus_error = f"invalid entry on line {lineno} — run scripts/build_corpus_index.py ({e})"
                break
        if corpus_error:
            err(corpus, corpus_error)
        else:
            for html_path in html_pages:
                if not ADDRESS_DIR.match(html_path.parent.name):
                    continue
                rel_dir = "/" + html_path.parent.relative_to(ROOT).as_posix() + "/"
                if rel_dir not in indexed_paths:
                    err(html_path, "not in corpus.jsonl — "
                                   "run scripts/build_corpus_index.py")
            gone = [p for p in indexed_paths
                    if not (ROOT / p.strip("/") / "index.html").exists()]
            if gone:
                err(corpus, f"{len(gone)} indexed page(s) no longer exist, "
                            f"starting {sorted(gone)[0]} — run scripts/build_corpus_index.py")
            else:
                # Then the lines themselves. A page's sources, year or hook can
                # change without its path changing, and CI fails on the diff a
                # rebuild leaves; catch it here, so a run that skipped the
                # rebuild hears about it before it pushes.
                import build_corpus_index
                if build_corpus_index.corpus_body()[0] != corpus.read_text(encoding="utf-8"):
                    err(corpus, "out of date with the pages' data.json — "
                                "run scripts/build_corpus_index.py (or build_site.py) and commit it")

    # Entries in the backlog that no longer belong there. Reported as one
    # error, not one per page: the file is 1,010 lines long today and the sweep
    # that empties it would otherwise print a thousand identical complaints.
    if backlog_stale:
        err(BACKLOG_PATH,
            f"{len(backlog_stale)} listed page(s) no longer need grandfathering "
            f"— they render cleanly now, or have opted out. Drop them: "
            f"python3 scripts/validate.py --prune-render-backlog")

    if errors:
        print(f"FAIL — {len(errors)} problem(s):")
        for e in errors:
            print(f"  - {e}")
    else:
        print(f"OK — {len(html_pages)} page(s) pass the contract")

    # Always, pass or fail. An opt-out is a page that has stopped tracking
    # site-wide design changes, and a backlogged page is one whose HTML nothing
    # is checking; both are invisible unless something says them out loud.
    print(f'     {len(opted_out)} page(s) opted out of rendering ("rendered": false)')
    if backlogged:
        print(f"     {len(backlogged)} page(s) awaiting the render sweep "
              f"(scripts/render-backlog.txt)")
    return 1 if errors else 0


def prune_backlog() -> int:
    """Drop the entries in render-backlog.txt that no longer need to be there.

    Removal only, never addition — that is what keeps the file a ratchet. A
    page that starts failing the parity check cannot be silenced by running
    this; it has to be re-rendered.
    """
    if not BACKLOG_PATH.exists():
        print("no scripts/render-backlog.txt — nothing to prune")
        return 0
    lines = BACKLOG_PATH.read_text(encoding="utf-8").splitlines()
    still: set = set()
    for rel in sorted(BACKLOG):
        page_dir = ROOT / rel
        data_path = page_dir / "data.json"
        html_path = page_dir / "index.html"
        if not (data_path.exists() and html_path.exists()):
            continue
        try:
            data = json.loads(data_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            still.add(rel)   # the page's own checks will report the bad JSON
            continue
        if not seed_pages.renders(data):
            continue
        try:
            expected = seed_pages.render_html(data)
        except Exception:
            still.add(rel)
            continue
        if html_path.read_text(encoding="utf-8") != expected:
            still.add(rel)

    kept = [ln for ln in lines
            if not ln.strip() or ln.lstrip().startswith("#") or ln.strip() in still]
    if len(kept) == len(lines):
        print(f"scripts/render-backlog.txt: {len(still)} entr(ies), nothing to prune")
        return 0
    if still:
        BACKLOG_PATH.write_text("\n".join(kept) + "\n", encoding="utf-8")
    else:
        BACKLOG_PATH.unlink()   # the sweep is done; the file has no reason to exist
    print(f"scripts/render-backlog.txt: dropped {len(BACKLOG) - len(still)} entr(ies), "
          + (f"{len(still)} left" if still else "backlog empty — file removed"))
    return 0


if __name__ == "__main__":
    if "--prune-render-backlog" in sys.argv[1:]:
        sys.exit(prune_backlog())
    sys.exit(main())
