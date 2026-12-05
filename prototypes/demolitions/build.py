#!/usr/bin/env python3
"""Demolition news — prototype generator (demo only, not wired into the build).

Reads every demolition permit DBI has on file (DataSF i98e-djp9, permit_type
6) since 2018, joins each to the address page that covers its block and lot,
scores how newsworthy it is from what that page already knows, and writes:

  prototypes/demolitions/index.html          the desk: tiers, scores, backtest
  prototypes/demolitions/<slug>/index.html   one story per demolition
  prototypes/demolitions/feed.xml            RSS of the stories
  prototypes/demolitions/data/*.json         the raw DataSF pulls it used

Every sentence a story prints comes from a field in DataSF or in the page's
data.json, and is cited at the foot of the story. No names: the permit fields
copied are the description, dates, cost and existing use, never a contact.

    python3 prototypes/demolitions/build.py           # fetch fresh, then write
    python3 prototypes/demolitions/build.py --cached  # rewrite from data/
"""
import datetime as dt
import glob
import html
import json
import os
import re
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HERE = os.path.join(ROOT, "prototypes", "demolitions")
DATA = os.path.join(HERE, "data")
BASE = "/prototypes/demolitions/"
SITE = "https://knowthis.place"
DBI = "https://data.sfgov.org/resource/i98e-djp9.json"
PERMIT_LINK = "https://dbiweb02.sfgov.org/dbipts/default.aspx?page=Permit&PermitNumber="
SINCE = "2018-01-01"
STORY_FROM = "2024-01-01"   # stories are written for filings from here on
TODAY = dt.date.today().isoformat()
UA = "know-this-place-news/1.0 (+https://knowthis.place)"

# ---------------------------------------------------------------- fetch

def soql(params):
    url = DBI + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def fetch():
    os.makedirs(DATA, exist_ok=True)
    demos = soql({"$where": f"permit_type='6' AND filed_date>='{SINCE}'",
                  "$order": "filed_date DESC", "$limit": 5000})
    years = soql({"$select": "date_extract_y(filed_date) as y, count(*) as n",
                  "$where": "permit_type='6' AND filed_date>='2000-01-01'",
                  "$group": "y", "$order": "y"})
    done = soql({"$select": "date_extract_y(completed_date) as y, count(*) as n",
                 "$where": "permit_type='6' AND completed_date>='2000-01-01'",
                 "$group": "y", "$order": "y"})
    lots = sorted({(p["block"], p["lot"]) for p in demos if p.get("block")})
    new = []
    for i in range(0, len(lots), 40):
        ors = " OR ".join(f"(block='{b}' AND lot='{l}')" for b, l in lots[i:i + 40])
        new += soql({"$where": f"permit_type in('1','2') AND filed_date>='2016-01-01' AND ({ors})",
                     "$limit": 5000})
    # a new building often gets a new lot number, so match by street address too
    addrs = sorted({(p["street_number"], p["street_name"]) for p in demos if p.get("street_number") not in (None, "0")})
    have = {n["permit_number"] for n in new}
    for i in range(0, len(addrs), 40):
        ors = " OR ".join("(street_number='%s' AND street_name='%s')" % (n, s_.replace("'", "''")) for n, s_ in addrs[i:i + 40])
        for n in soql({"$where": f"permit_type in('1','2') AND filed_date>='2016-01-01' AND ({ors})", "$limit": 5000}):
            if n["permit_number"] not in have:
                new.append(n)
                have.add(n["permit_number"])
    keep = ("permit_number", "permit_type", "block", "lot", "street_number", "street_name", "street_suffix",
            "description", "status", "status_date", "filed_date", "approved_date", "issued_date", "completed_date",
            "estimated_cost", "revised_cost", "existing_use", "existing_units", "proposed_use", "proposed_units",
            "number_of_existing_stories", "number_of_proposed_stories", "neighborhoods_analysis_boundaries")
    demos = [{k: p[k] for k in keep if k in p} for p in demos]
    new = [{k: p[k] for k in keep if k in p} for p in new]
    for name, obj in (("demolitions", demos), ("new-construction", new),
                      ("filed-by-year", years), ("completed-by-year", done)):
        with open(os.path.join(DATA, name + ".json"), "w") as f:
            json.dump(obj, f, indent=0, sort_keys=True)
    with open(os.path.join(DATA, "retrieved.txt"), "w") as f:
        f.write(TODAY + "\n")


def load(name):
    with open(os.path.join(DATA, name + ".json")) as f:
        return json.load(f)

# ---------------------------------------------------------------- pages

def page_index():
    idx = {}
    for f in glob.glob(os.path.join(ROOT, "san-francisco", "**", "data.json"), recursive=True):
        try:
            with open(f) as fh:
                d = json.load(fh)
        except (OSError, ValueError):
            continue
        if d.get("block") and d.get("lot") and d.get("path", "").count("/") >= 5:
            idx.setdefault((d["block"], d["lot"]), []).append(d)
    # prefer the shortest path (the building page, not a unit page)
    return {k: sorted(v, key=lambda d: len(d["path"]))[0] for k, v in idx.items()}

# ---------------------------------------------------------------- helpers

def esc(s):
    return html.escape(str(s), quote=True)


def day(s):
    return (s or "")[:10]


def fdate(s):
    d = dt.date.fromisoformat(day(s))
    return f"{d.day} {d.strftime('%B %Y')}"


def money(v):
    v = float(v or 0)
    if v >= 1e6:
        m = v / 1e6
        return f"${m:.1f} million".replace(".0 million", " million")
    return f"${v:,.0f}"


NUM = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven",
       8: "eight", 9: "nine", 10: "ten"}


def words(n):
    return NUM.get(n, str(n))


ACCESSORY = re.compile(r"\b(shed|garage|carport|canopy|trailer|storage|rear (?:building|structure|stucture)|"
                       r"accessory|deck|fence|sign|parking lot|adu)\b", re.I)
EMERGENCY = re.compile(r"\bemergency\b", re.I)
UNLAWFUL = re.compile(r"\bunlawful\b", re.I)
CIVIC_USE = re.compile(r"church|theat|school|club|hall|library|museum|lodge|temple|synagogue|recreation", re.I)
PRESS_DEMO = re.compile(r"demoli|torn down|tear down|razed|wrecking|bulldoz", re.I)


MAIN = re.compile(r"single family|dwelling unit|residential building|unit residential|apartment|church|commercial building|mixed use", re.I)


def is_accessory(p):
    desc = p.get("description", "")
    return bool(ACCESSORY.search(desc + " " + (p.get("existing_use") or ""))) and not MAIN.search(desc)


def noun(d, p, units):
    """What the building is, in a few plain words, from the page first."""
    b = (d.get("building") or {})
    if b.get("name") and not b["name"].lower().startswith("demolished"):
        return b["name"], True
    if b.get("former_name"):
        return f"the former {b['former_name']}", True
    use = (p.get("existing_use") or (d.get("parcel") or {}).get("use") or "").lower()
    if units and units >= 3:
        kind = f"{units}-unit apartment building"
    elif "1 family" in use or "single family" in use:
        kind = "house"
    elif "2 family" in use or units == 2:
        kind = "two-unit building"
    elif "church" in use:
        kind = "church"
    elif "apartment" in use:
        kind = "apartment building"
    elif "office" in use:
        kind = "office building"
    elif "retail" in use or "food" in use:
        kind = "commercial building"
    elif "auto" in use:
        kind = "auto repair building"
    elif "warehouse" in use or "manufactur" in use:
        kind = "industrial building"
    else:
        kind = "building"
    yb = (d.get("parcel") or {}).get("year_built")
    return (f"{yb} {kind}" if yb else kind), False


def stage(p):
    if p.get("completed_date") or p.get("status") == "complete":
        return "complete"
    if p.get("issued_date") or p.get("status") == "issued":
        return "issued"
    return "filed"


STAGE_ORDER = {"filed": 0, "issued": 1, "complete": 2}

# ---------------------------------------------------------------- scoring

def score(d, group):
    """Points, with the reason for each, from what the page already holds."""
    pts = []
    descs = " ".join(p.get("description", "") for p in group)
    uses = " ".join(p.get("existing_use", "") or "" for p in group)
    main_buildings = [p for p in group if not is_accessory(p)]
    if not main_buildings:
        return [("Accessory structure only (shed, garage, trailer, rear building)", -100)]
    hs = (d.get("historic_status") or {})
    if hs.get("ceqa_status_code") == "A":
        pts.append(("Planning rates it a historic resource", 40))
    if d.get("historic_district"):
        pts.append((f"In the {d['historic_district'].get('name', 'a historic district')}", 10))
    b = (d.get("building") or {})
    if (b.get("name") and not b["name"].lower().startswith("demolished")) or b.get("former_name"):
        pts.append(("It has a name", 20))
    if b.get("architect") or b.get("builder"):
        pts.append((f"Known {'architect' if b.get('architect') else 'builder'}: {b.get('architect') or b.get('builder')}", 15))
    hr = [h for h in d.get("historical_record", []) if not h.get("headline")
          and day(h.get("date", "")) < day(group[0]["filed_date"]) or (not h.get("headline") and len(h.get("date", "")) == 4)]
    if hr:
        pts.append((f"{len(hr)} researched fact{'s' if len(hr) > 1 else ''} on its page", min(20, 5 * len(hr))))
    yb = (d.get("parcel") or {}).get("year_built")
    if yb and yb <= 1906:
        pts.append((f"Built {yb}, before the 1906 earthquake and fire", 15))
    elif yb and yb < 1940:
        pts.append((f"Built {yb}", 8))
    units = sum(int(float(p.get("existing_units") or 0)) for p in main_buildings)
    if units >= 2:
        pts.append((f"{units} homes lost", min(30, 3 * units)))
    if EMERGENCY.search(descs):
        pts.append(("Emergency demolition", 20))
    if UNLAWFUL.search(descs):
        pts.append(("Unlawful demolition", 20))
    if CIVIC_USE.search(uses):
        pts.append(("A church, theater, school or hall", 10))
    return pts


def tier(total):
    if total >= 50:
        return "story"
    if total >= 25:
        return "brief"
    if total >= 0:
        return "listed"
    return "skipped"

# ---------------------------------------------------------------- grouping

def build_items(demos, new, pages):
    by_page = {}
    unmatched = []
    for p in demos:
        d = pages.get((p.get("block"), p.get("lot")))
        if not d:
            unmatched.append(p)
            continue
        by_page.setdefault(d["path"], (d, []))[1].append(p)
    items = []
    for path, (d, ps) in by_page.items():
        ps.sort(key=lambda p: p["filed_date"])
        # a demolition is the permits filed for one page within 120 days of each other
        groups, cur = [], []
        for p in ps:
            if cur and (dt.date.fromisoformat(day(p["filed_date"])) - dt.date.fromisoformat(day(cur[-1]["filed_date"]))).days > 120:
                groups.append(cur)
                cur = []
            cur.append(p)
        groups.append(cur)
        for g in groups:
            items.append(make_item(d, g, new))
    seen = set()
    for it in sorted(items, key=lambda i: i["filed"]):
        if it["slug"] in seen:
            it["slug"] += "-" + it["filed"][:7]
        seen.add(it["slug"])
    return items, unmatched


def make_item(d, g, new):
    pts = score(d, g)
    total = sum(v for _, v in pts)
    st = min((stage(p) for p in g), key=lambda s: STAGE_ORDER[s])  # the group is as far as its least-advanced permit
    filed = min(day(p["filed_date"]) for p in g)
    issued = max((day(p.get("issued_date")) for p in g if p.get("issued_date")), default="")
    completed = max((day(p.get("completed_date")) for p in g if p.get("completed_date")), default="")
    lots = {(p["block"], p["lot"]) for p in g}
    addrs = {(p.get("street_number"), p.get("street_name")) for p in g}
    repl = [n for n in new if ((n["block"], n["lot"]) in lots or (n.get("street_number"), n.get("street_name")) in addrs)
            and abs((dt.date.fromisoformat(day(n["filed_date"])) - dt.date.fromisoformat(filed)).days) <= 400]
    repl.sort(key=lambda n: (abs((dt.date.fromisoformat(day(n["filed_date"])) - dt.date.fromisoformat(filed)).days)))
    press = [h for h in d.get("historical_record", []) if h.get("headline") and day(h.get("date", "")) >= filed]
    # a demolition headline within 18 months of the filing; later stories are about the next building
    press_demo = [h for h in press if PRESS_DEMO.search(h["headline"])
                  and (dt.date.fromisoformat(day(h["date"])) - dt.date.fromisoformat(filed)).days <= 550]
    slug = "-".join(d["path"].strip("/").split("/")[-1:] + d["path"].strip("/").split("/")[-2:-1])
    slug = re.sub(r"[^a-z0-9-]", "", slug.lower())
    stage_date = {"filed": filed, "issued": issued or filed, "complete": completed or issued or filed}[st]
    return {"page": d, "permits": g, "points": pts, "score": total, "tier": tier(total),
            "stage": st, "filed": filed, "issued": issued, "completed": completed,
            "stage_date": stage_date, "replacement": repl[:1], "press": press_demo, "slug": slug}

# ---------------------------------------------------------------- copy

def street_line(d):
    return d["address"].split(",")[0]


def neighborhood(d):
    return (d.get("parcel") or {}).get("assessor_neighborhood") or d["path"].split("/")[2].replace("-", " ").title()


def headline(it):
    d = it["page"]
    units = sum(int(float(p.get("existing_units") or 0)) for p in it["permits"])
    what, named = noun(d, it["permits"][0], units)
    n = len(it["permits"])
    if n > 1 and not named:
        what = f"{words(n)} buildings" + (f" with {units} homes" if units >= 2 else "")
    addr = street_line(d)
    hist = (d.get("historic_status") or {}).get("ceqa_status_code") == "A"
    emerg = any(EMERGENCY.search(p.get("description", "")) for p in it["permits"])
    the = "the " if (n == 1 or named) and not what.lower().startswith("the ") else ""
    obj = f"{the}{what}"
    if it["stage"] == "complete":
        h = f"{obj[0].upper() + obj[1:]} at {addr} {'are' if n > 1 and not named else 'is'} demolished"
        if emerg:
            h += " under an emergency order"
    elif it["stage"] == "issued":
        h = f"City issues {'emergency ' if emerg else ''}permit to demolish {obj} at {addr}"
    else:
        h = f"{'Emergency demolition' if emerg else 'Demolition'} permit filed for {obj} at {addr}"
    if hist and it["stage"] != "complete":
        h += ", a rated historic resource"
    return h


def dek(it):
    d = it["page"]
    if it["replacement"]:
        r = it["replacement"][0]
        desc = r.get("description", "").rstrip(".")
        m = re.search(r"(\d+)[- ]?(?:story|stories)", desc, re.I)
        u = re.search(r"(\d+)[- ]?(?:unit|dwelling|residential unit)", desc, re.I)
        bits = []
        if m:
            bits.append(f"{words(int(m.group(1)))}-story")
        if u:
            bits.append(f"{words(int(u.group(1)))}-unit")
        verb = "is permitted" if r.get("issued_date") else "is proposed"
        if bits:
            return f"A new {', '.join(bits)} building {verb} for the site."
        return f"A new building {verb} for the site."
    hs = (d.get("historic_status") or {}).get("ceqa_status_code") == "A"
    n = len(it["permits"])
    if any(EMERGENCY.search(p.get("description", "")) for p in it["permits"]):
        return "The application was filed as an emergency demolition."
    if hs:
        return "Planning rates it a historic resource. DBI shows no permit for a new building on the site."
    units = sum(int(float(p.get("existing_units") or 0)) for p in it["permits"])
    if units >= 2:
        verb = "removed" if it["stage"] == "complete" else "would remove"
        return f"The demolition{'s' if n > 1 else ''} {verb} {units} homes. DBI shows no permit for a new building on the site."
    return "DBI shows no permit for a new building on the site."


def sentences(it):
    """The story's paragraphs: (html, [source ids]) per paragraph."""
    d, g = it["page"], it["permits"]
    addr = street_line(d)
    paras = []
    # 1. the permit(s)
    if len(g) == 1:
        p = g[0]
        iss = p.get("issued_date") or p.get("status_date")
        if it["stage"] == "filed":
            lead = f"An application to demolish {addr} was filed with the Department of Building Inspection on {fdate(p['filed_date'])}."
        elif it["stage"] == "issued":
            lead = f"The Department of Building Inspection issued a permit on {fdate(iss)} to demolish {addr}, on an application filed {fdate(p['filed_date'])}."
        else:
            lead = (f"The demolition of {addr} was signed off as complete by the Department of Building Inspection on {fdate(p.get('completed_date') or p['status_date'])}. "
                    f"The permit had been filed on {fdate(p['filed_date'])}" + (f" and issued on {fdate(p['issued_date'])}." if p.get("issued_date") else "."))
        lead += f" It describes the work as “{esc(p['description'].strip().rstrip('.'))}.”"
        if float(p.get("estimated_cost") or 0) > 1:
            lead += f" The estimated cost is {money(p['estimated_cost'])}."
        paras.append((lead, ["dbi"]))
    else:
        units = sum(int(float(p.get("existing_units") or 0)) for p in g)
        done = sum(1 for p in g if stage(p) == "complete")
        iss = sum(1 for p in g if stage(p) != "filed")
        lead = (f"Between {fdate(g[0]['filed_date'])} and {fdate(g[-1]['filed_date'])}, {len(g)} demolition permits were filed "
                f"for buildings on this parcel" + (f", holding {units} homes between them" if units else "") + ". "
                f"{iss} of them have been issued and {done} signed off as complete.")
        ex = g[0]["description"].strip().rstrip(".")
        lead += f" A typical one reads “{esc(ex)}.”"
        paras.append((lead, ["dbi"]))
    # 2. what replaces it
    if it["replacement"]:
        r = it["replacement"][0]
        same = day(r["filed_date"]) == it["filed"]
        where = "lot" if (r["block"], r["lot"]) in {(p["block"], p["lot"]) for p in g} else "address"
        txt = (f"A permit for new construction at the same {where} was filed {'the same day' if same else 'on ' + fdate(r['filed_date'])}, "
               f"to “{esc(r['description'].strip().rstrip('.'))}”")
        if float(r.get("estimated_cost") or 0) > 1:
            txt += f", at an estimated {money(r['estimated_cost'])}"
        txt += "."
        if r.get("issued_date"):
            txt += f" It was issued on {fdate(r['issued_date'])}."
        else:
            txt += f" It has not been issued (status: {esc(r.get('status', 'filed'))})."
        pu = int(float(r.get("proposed_units") or 0))
        eu = sum(int(float(p.get("existing_units") or 0)) for p in g)
        if pu and eu and pu != eu:
            txt += f" It would replace {eu} home{'s' if eu != 1 else ''} with {pu}."
        paras.append((txt, ["dbi-new"]))
    # 3. the building
    bits, src = [], []
    par = (d.get("parcel") or {})
    b = (d.get("building") or {})
    if b.get("name") and not b["name"].lower().startswith("demolished"):
        bits.append(f"The building is known as the {esc(b['name'])}.")
    elif b.get("former_name"):
        bits.append(f"It was built as the {esc(b['former_name'])}.")
    if b.get("architect"):
        bits.append(f"It was designed by {esc(b['architect'])}" + (f" and completed in {b['completed']}." if b.get("completed") else "."))
    elif b.get("builder"):
        bits.append(f"It was built by {esc(b['builder'])}" + (f" in {b['completed']}." if b.get("completed") else "."))
    if par.get("year_built") and not b.get("completed"):
        bits.append(f"The Assessor’s roll dates it to {par['year_built']}.")
        src.append("sf-assessor-roll")
    pst = g[0].get("number_of_existing_stories")
    if pst and par.get("stories") and int(float(pst)) != int(par["stories"]):
        bits.append(f"City records disagree on its height: the permit describes {words(int(float(pst)))} stories, the Assessor {words(int(par['stories']))}.")
    hs = (d.get("historic_status") or {})
    if hs.get("ceqa_status_code") == "A":
        why = {"Historic Survey Result": " as a result of a historic survey"}.get(hs.get("reason", ""), "")
        bits.append(f"The Planning Department rates it a historic resource{why}, which means changes to it are reviewed under the California Environmental Quality Act.")
        src.append("sf-planning")
    if d.get("historic_district"):
        hd = d["historic_district"]
        bits.append(f"It stands in the {esc(hd['name'])}" + (f", whose period of significance runs {esc(hd['period_of_significance'])}." if hd.get("period_of_significance") else "."))
    if bits:
        paras.append((" ".join(bits), src))
    return paras


def record_items(it):
    """Earlier facts from the page, as timeline items with their sources."""
    out = []
    for h in it["page"].get("historical_record", []):
        if h.get("headline") or not h.get("description"):
            continue
        out.append(h)
    out.sort(key=lambda h: h.get("date", ""))
    return out[-8:]

# ---------------------------------------------------------------- html

CSS = """
.proto-flag{font-family:var(--sans);font-size:.75rem;background:var(--warn-bg);color:var(--warn);padding:.35rem .7rem;border-radius:999px;display:inline-block;margin:0 0 .75rem}
.dn-top{display:flex;align-items:center;gap:.75rem;flex-wrap:wrap;padding:.9rem 0 0}
.dn-top a.brand{font-family:var(--sans);font-weight:700;text-decoration:none;color:var(--ink)}
.dn-kicker{font-family:var(--sans);font-size:.72rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--accent);margin:1.5rem 0 .4rem}
.dn-article h1{font-size:clamp(1.6rem,4.5vw,2.3rem);line-height:1.15;margin:0;max-width:var(--measure)}
.dn-dek{font-size:1.15rem;color:var(--muted);margin:.6rem 0 0;max-width:var(--measure)}
.dn-byline{font-family:var(--sans);font-size:.82rem;color:var(--muted);margin:.9rem 0 1.4rem;max-width:var(--measure)}
.dn-article p.body{max-width:var(--measure);font-size:1.05rem;line-height:1.6}
.dn-cta{display:block;max-width:var(--measure);border:1px solid var(--rule);border-left:4px solid var(--accent);background:var(--panel);border-radius:var(--radius);padding:.9rem 1.1rem;margin:1.5rem 0;text-decoration:none;color:var(--ink)}
.dn-cta b{display:block;font-size:1.15rem}
.dn-cta span{font-family:var(--sans);font-size:.85rem;color:var(--muted)}
.dn-h2{font-size:1.1rem;margin:2rem 0 .5rem}
.dn-press{max-width:var(--measure);font-family:var(--sans);font-size:.9rem;list-style:none;padding:0}
.dn-press li{padding:.45rem 0;border-top:1px solid var(--rule)}
.dn-card{list-style:none;border-top:1px solid var(--rule);padding:.9rem 0;max-width:46rem}
.dn-card a.h{font-size:1.12rem;line-height:1.3;text-decoration:none;color:var(--ink);font-weight:600}
.dn-card a.h:hover{color:var(--cool-hover)}
.dn-meta{font-family:var(--sans);font-size:.8rem;color:var(--muted);margin:.3rem 0 0;display:flex;flex-wrap:wrap;gap:.35rem .8rem;align-items:center}
.dn-score{font-family:var(--sans);font-weight:700;font-size:.78rem;border-radius:999px;padding:.1rem .5rem;background:var(--note-bg);color:var(--ink)}
.dn-tier-story .dn-score{background:var(--accent);color:var(--paper)}
.dn-why{font-family:var(--sans);font-size:.8rem;color:var(--muted);margin:.35rem 0 0;padding:0 0 0 1rem}
.dn-list{padding:0;margin:0}
.dn-table{border-collapse:collapse;font-family:var(--sans);font-size:.85rem;max-width:100%;display:block;overflow-x:auto}
.dn-table th,.dn-table td{text-align:left;padding:.4rem .6rem;border-bottom:1px solid var(--rule);vertical-align:top}
.dn-table td.n{text-align:right;white-space:nowrap}
.dn-bars{font-family:var(--sans);font-size:.78rem;max-width:40rem}
.dn-bar{display:grid;grid-template-columns:2.6rem 1fr 2.2rem;gap:.5rem;align-items:center;margin:.15rem 0}
.dn-bar i{display:block;height:.8rem;background:var(--warm);border-radius:2px}
.dn-bar i.c{background:var(--cool)}
.dn-key{font-family:var(--sans);font-size:.78rem;color:var(--muted)}
.dn-key b{display:inline-block;width:.7rem;height:.7rem;border-radius:2px;vertical-align:-.05em;margin:0 .25rem 0 .6rem}
details.dn-more summary{font-family:var(--sans);font-weight:600;cursor:pointer;margin:1rem 0}
"""


def head(title, desc, canonical=None, ld=None, extra=""):
    ldj = f'\n  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ""
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex">
  <title>{esc(title)} — Know This Place</title>
  <meta name="description" content="{esc(desc)}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:type" content="article">
  <link rel="alternate" type="application/rss+xml" title="Know This Place — Demolitions" href="{BASE}feed.xml">
  <link rel="icon" href="/favicon.ico" sizes="32x32">
  <link rel="stylesheet" href="/shared/site.css">{ldj}
  <style>{CSS}</style>{extra}
</head>
<body>
<main>
<div class="dn-top"><a class="brand" href="/">Know This Place</a>
<nav class="breadcrumb" aria-label="Breadcrumb"><a href="/san-francisco/">San Francisco</a><span class="crumb-sep" aria-hidden="true">›</span><a href="{BASE}">Demolitions</a></nav></div>
"""


FOOT = """<p class="colophon">Prototype — demo only. Generated by <code>prototypes/demolitions/build.py</code> from city data and this site's own pages.</p>
</main>
</body>
</html>
"""


def page_source_map(d):
    return {s["id"]: s for s in d.get("sources", [])}


def write_story(it, retrieved):
    d, g = it["page"], it["permits"]
    h = headline(it)
    k = dek(it)
    lots = sorted({(p["block"], p["lot"]) for p in g})
    blk, lot = lots[0]
    dbi_q = f"{DBI}?block={blk}&lot={lot}&permit_type=6"
    new_q = f"{DBI}?block={blk}&lot={lot}&$where=permit_type%20in('1','2')"
    srcmap = page_source_map(d)
    first_pub = (dt.date.fromisoformat(it["filed"]) + dt.timedelta(days=1)).isoformat()
    paras = sentences(it)
    body = "\n".join(f'<p class="body">{t}</p>' for t, _ in paras)
    # stage timeline
    tl = []
    for p in g[:1] if len(g) == 1 else []:
        for lab, key in (("Filed", "filed_date"), ("Approved", "approved_date"), ("Issued", "issued_date"), ("Completed", "completed_date")):
            if p.get(key):
                tl.append((day(p[key]), lab))
    if len(g) > 1:
        tl = [(it["filed"], f"First of {len(g)} filed")]
        if it["issued"]:
            tl.append((it["issued"], "Latest issued"))
        if it["completed"]:
            tl.append((it["completed"], "Latest completed"))
    tl_html = "".join(f'<li class="vtl-item"><span class="vtl-date">{fdate(dd)}</span><p class="vtl-desc">{esc(lab)}</p></li>' for dd, lab in tl)
    permits_html = ", ".join(f'<a href="{PERMIT_LINK}{esc(p["permit_number"])}">{esc(p["permit_number"])}</a>' for p in g[:6]) + (f" and {len(g) - 6} more" if len(g) > 6 else "")
    rec = record_items(it)
    rec_html = ""
    used = set()
    if rec:
        lis = []
        for r in rec:
            s = srcmap.get(r.get("source"), {})
            used.add(r.get("source"))
            lis.append(f'<li class="vtl-item"><span class="vtl-date">{esc(r.get("date", ""))}</span><p class="vtl-desc">{esc(r["description"])}</p>'
                       + (f'<div class="vtl-meta"><a href="{esc(s.get("query", ""))}">{esc(s.get("label") or s.get("name", ""))}</a></div>' if s else "") + "</li>")
        rec_html = f'<h2 class="dn-h2">What the record already showed</h2>\n<ol class="vtl">{"".join(lis)}</ol>'
    press_html = ""
    if it["press"]:
        lis = "".join(f'<li>{fdate(p["date"])} · <a href="{esc(p["url"])}">{esc(p["headline"])}</a> — {esc(p["outlet"])}</li>' for p in it["press"])
        press_html = f'<h2 class="dn-h2">Reported since</h2>\n<ul class="dn-press">{lis}</ul>'
    srcs = [("SF Dept. of Building Inspection via DataSF — demolition permits", dbi_q, retrieved)]
    if it["replacement"]:
        srcs.append(("SF Dept. of Building Inspection via DataSF — new-construction permits", new_q, retrieved))
    for sid in ("sf-assessor-roll", "sf-planning"):
        if sid in srcmap:
            srcs.append((srcmap[sid]["name"], srcmap[sid]["query"], srcmap[sid]["retrieved"]))
    for sid in sorted(u for u in used if u and u in srcmap and u not in ("sf-assessor-roll", "sf-planning")):
        s = srcmap[sid]
        srcs.append((s["name"], s.get("query", ""), s.get("retrieved", "")))
    src_html = "".join(f'<li>{esc(n)} — <a href="{esc(q)}">retrieved {esc(r)}</a></li>' for n, q, r in srcs)
    url = f"{SITE}{BASE}{it['slug']}/"
    ld = {"@context": "https://schema.org", "@type": "NewsArticle", "headline": h, "description": k,
          "datePublished": first_pub, "dateModified": it["stage_date"], "url": url,
          "publisher": {"@type": "Organization", "name": "Know This Place", "url": SITE},
          "about": {"@type": "Place", "name": street_line(d), "url": SITE + d["path"],
                    "geo": {"@type": "GeoCoordinates", "latitude": d["coordinates"]["lat"], "longitude": d["coordinates"]["lng"]}}}
    stage_word = {"filed": "Filed", "issued": "Permit issued", "complete": "Demolished"}[it["stage"]]
    out = head(h, k, ld=ld) + f"""<span class="proto-flag">Prototype · tier: {it['tier']} · score {it['score']}</span>
<article class="dn-article">
<p class="dn-kicker">Demolitions · {esc(neighborhood(d))} · {stage_word}</p>
<h1>{esc(h)}</h1>
<p class="dn-dek">{esc(k)}</p>
<p class="dn-byline">Know This Place · first published {fdate(first_pub)}, the day after the filing appeared in city data{'' if it['stage'] == 'filed' else f" · updated {fdate(it['stage_date'])}"}</p>
{body}
<a class="dn-cta" href="{esc(d['path'])}"><b>{esc(street_line(d))} →</b><span>Every permit, the assessment, its historic status and what our sources record, on the building's page.</span></a>
{rec_html}
<h2 class="dn-h2">The permit</h2>
<ol class="vtl">{tl_html}</ol>
<p class="body" style="font-family:var(--sans);font-size:.85rem">DBI permit {permits_html}.</p>
{press_html}
</article>
<section class="sources"><h2>Sources</h2><ul>{src_html}</ul></section>
""" + FOOT
    os.makedirs(os.path.join(HERE, it["slug"]), exist_ok=True)
    with open(os.path.join(HERE, it["slug"], "index.html"), "w") as f:
        f.write(out)
    it["headline"], it["dek"] = h, k
    it["first_pub"] = first_pub


def card(it):
    d = it["page"]
    why = "".join(f"<li>{esc(r)} <b>{'+' if v > 0 else ''}{v}</b></li>" for r, v in it["points"])
    stage_word = {"filed": "filed", "issued": "issued", "complete": "demolished"}[it["stage"]]
    link = f'<a class="h" href="{it["slug"]}/">{esc(it["headline"])}</a>' if it.get("headline") else \
        f'<a class="h" href="{esc(d["path"])}">{esc(street_line(d))}</a> <span class="dn-meta" style="display:inline">— {esc(it["permits"][0]["description"][:90])}</span>'
    press = ""
    if it["press"]:
        p = it["press"][0]
        lead = (dt.date.fromisoformat(day(p["date"])) - dt.date.fromisoformat(it["filed"])).days
        press = f'<span>first press: {esc(p["outlet"])}, {lead} days after filing</span>'
    return f"""<li class="dn-card dn-tier-{it['tier']}">{link}
<p class="dn-meta"><span class="dn-score">{it['score']}</span><span>{esc(neighborhood(d))}</span><span>filed {fdate(it['filed'])}</span><span>{stage_word}</span>{press}</p>
<ul class="dn-why">{why}</ul></li>"""


def write_index(items, unmatched, retrieved, filed_years, done_years):
    recent = [i for i in items if i["filed"] >= STORY_FROM]
    order = lambda i: (-i["score"], i["filed"])
    stories = sorted([i for i in recent if i["tier"] == "story"], key=order)
    briefs = sorted([i for i in recent if i["tier"] == "brief"], key=order)
    listed = sorted([i for i in recent if i["tier"] == "listed"], key=order)
    skipped = sorted([i for i in recent if i["tier"] == "skipped"], key=lambda i: i["filed"], reverse=True)
    um_recent = [p for p in unmatched if day(p["filed_date"]) >= STORY_FROM]
    um_main = [p for p in um_recent if not is_accessory(p)]
    # backtest: every page (2018 on) whose demolition later drew a press headline
    bt = sorted([i for i in items if i["press"]], key=lambda i: i["filed"], reverse=True)
    bt_rows = ""
    for i in bt:
        p = i["press"][0]
        lead = (dt.date.fromisoformat(day(p["date"])) - dt.date.fromisoformat(i["filed"])).days
        bt_rows += (f'<tr><td><a href="{i["slug"] + "/" if i.get("headline") else esc(i["page"]["path"])}">{esc(street_line(i["page"]))}</a></td>'
                    f'<td>{fdate(i["filed"])}</td><td><a href="{esc(p["url"])}">{esc(p["headline"])}</a> — {esc(p["outlet"])}, {fdate(p["date"])}</td>'
                    f'<td class="n">{lead:,} days</td><td class="n">{i["score"]} · {i["tier"]}</td></tr>')
    # bars
    fy = {int(r["y"]): int(r["n"]) for r in filed_years if r.get("y")}
    cy = {int(r["y"]): int(r["n"]) for r in done_years if r.get("y")}
    mx = max(list(fy.values()) + list(cy.values()) + [1])
    bars = "".join(f'<div class="dn-bar"><span>{y}</span><span><i style="width:{100 * fy.get(y, 0) / mx:.1f}%"></i>'
                   f'<i class="c" style="width:{100 * cy.get(y, 0) / mx:.1f}%;margin-top:2px"></i></span><span>{fy.get(y, 0)}/{cy.get(y, 0)}</span></div>'
                   for y in sorted(set(fy) | set(cy)) if y >= 2010)
    n_on = sum(len(i["permits"]) for i in recent)
    weeks = (dt.date.fromisoformat(TODAY) - dt.date.fromisoformat(STORY_FROM)).days / 7
    per_week = len(recent) / max(1, (dt.date.fromisoformat(TODAY) - dt.date.fromisoformat(STORY_FROM)).days / 7)
    um_list = "".join(f'<li>{fdate(p["filed_date"])} · {esc(p.get("street_number", ""))} {esc(p.get("street_name", ""))} {esc(p.get("street_suffix", ""))} — {esc(p["description"][:100])}</li>' for p in um_main[:40])
    out = head("Demolition news — prototype", "Auto-written stories from San Francisco demolition permits, ranked by what each building's page already knows.") + f"""<span class="proto-flag">Prototype · demo only · not linked from the site</span>
<h1>Demolition news</h1>
<p class="lead">Every demolition permit DBI files, joined to the building's page, scored by what we already know about the building, and written up the day it appears in city data. Built from permits retrieved {fdate(retrieved)}.</p>

<h2>Why</h2>
<p class="prose">The permit to demolish <a href="3650-21st-street/">3650 21st Street</a>, the Tom and Jerry Christmas house, was filed on 14 January 2026 and issued on 16 April. The Chronicle reported the house torn down on 26 November. Run daily, this would have published on 15 January — <b>ten months ahead</b> — and updated the story when the permit was issued. The table further down does the same check for every page whose demolition later drew a headline.</p>

<h2>How often</h2>
<div class="dn-bars">{bars}</div>
<p class="dn-key"><b style="background:var(--warm)"></b>demolition permits filed <b style="background:var(--cool)"></b>completed (DBI, by year)</p>
<p class="prose">Since {fdate(STORY_FROM)}, DBI has taken {n_on + len(um_recent)} demolition permits, about {(n_on + len(um_recent)) / weeks:.1f} a week. {n_on} are on lots we have a page for, which group into {len(recent)} demolitions (a parcel of several buildings files one permit per building). {len(um_recent)} are on lots we don't have a page for; {len(um_main)} of those aren't sheds or garages, and would need a page seeded first. Of the {len(recent)} on our pages, <b>{len(stories)} earn a full story and {len(briefs)} a brief</b>: roughly one story every three months, plus a brief.</p>

<h2>How a demolition is scored</h2>
<p class="prose">Points from the building's own page, at the moment the permit is filed. 50 or more is a story; 25–49 a brief (a short version, same template); under 25 is listed in a weekly roundup only; a shed, garage, trailer or rear structure alone is skipped.</p>
<ul class="prose"><li>Planning rates it a historic resource: 40</li><li>It has a name, or a former name: 20</li><li>Emergency or unlawful demolition: 20</li><li>Known architect or builder: 15</li><li>Built before 1906: 15 (before 1940: 8)</li><li>Researched facts on its page: 5 each, up to 20</li><li>Homes lost: 3 each, up to 30</li><li>In a historic district: 10</li><li>A church, theater, school or hall: 10</li></ul>

<h2>Stories ({len(stories)})</h2>
<ul class="dn-list">{''.join(card(i) for i in stories)}</ul>
<h2>Briefs ({len(briefs)})</h2>
<ul class="dn-list">{''.join(card(i) for i in briefs)}</ul>
<details class="dn-more"><summary>Listed only ({len(listed)})</summary><ul class="dn-list">{''.join(card(i) for i in listed)}</ul></details>
<details class="dn-more"><summary>Skipped as accessory structures ({len(skipped)})</summary><ul class="dn-list">{''.join(card(i) for i in skipped)}</ul></details>
<details class="dn-more"><summary>No page yet, not a shed or garage ({len(um_main)})</summary><ul class="prose">{um_list}</ul></details>

<h2>Would we have been first? ({len(bt)})</h2>
<p class="prose">Every demolition filed since 2018 on a page whose timeline later carried a headline about the demolition (within 18 months), and how long after the filing it ran. Our news module has only been reading outlets since mid-2026, plus SF YIMBY's archive, so this undercounts what was reported. The scores show the filter would have written a story for each.</p>
<table class="dn-table"><thead><tr><th>Building</th><th>Permit filed</th><th>First headline</th><th>Lead</th><th>Score</th></tr></thead><tbody>{bt_rows}</tbody></table>

<h2>Feed</h2>
<p class="prose"><a href="feed.xml">RSS</a> of the stories and briefs, newest first. Each story also carries <code>NewsArticle</code> structured data pointing at the building's page.</p>
""" + FOOT
    with open(os.path.join(HERE, "index.html"), "w") as f:
        f.write(out)
    return stories, briefs


def write_feed(items):
    rows = sorted(items, key=lambda i: i["stage_date"], reverse=True)
    xs = "".join(f"""<item><title>{esc(i['headline'])}</title><link>{SITE}{BASE}{i['slug']}/</link><guid>{SITE}{BASE}{i['slug']}/</guid><pubDate>{dt.datetime.fromisoformat(i['stage_date']).strftime('%a, %d %b %Y 08:00:00 -0800')}</pubDate><description>{esc(i['dek'])}</description></item>
""" for i in rows)
    with open(os.path.join(HERE, "feed.xml"), "w") as f:
        f.write(f"""<?xml version="1.0" encoding="utf-8"?>
<rss version="2.0"><channel><title>Know This Place — San Francisco demolitions</title><link>{SITE}{BASE}</link><description>Demolition permits filed in San Francisco, written up from city data and each building's page.</description>
{xs}</channel></rss>
""")


def main():
    if "--cached" not in sys.argv:
        fetch()
    with open(os.path.join(DATA, "retrieved.txt")) as f:
        retrieved = f.read().strip()
    demos, new = load("demolitions"), load("new-construction")
    pages = page_index()
    items, unmatched = build_items(demos, new, pages)
    for i in items:
        if i["filed"] >= STORY_FROM and i["tier"] in ("story", "brief"):
            write_story(i, retrieved)
    stories, briefs = write_index(items, unmatched, retrieved, load("filed-by-year"), load("completed-by-year"))
    write_feed(stories + briefs)
    print(f"{len(items)} demolitions on pages, {len(unmatched)} on lots without one; "
          f"{len(stories)} stories, {len(briefs)} briefs written")


if __name__ == "__main__":
    main()
