#!/usr/bin/env python3
"""A 1910s Edwards Abstract volume — building contracts and Board of Public Works
permits — from readers' lines to published pages, on top of ../dpb/.

The 1914-1916 runs did this with scripts that were never committed; this is
the rebuild of the 1917 run (2026-12-18), meant to serve 1918 onward unchanged
but for the environment variables.

  vol.py merge RUN out/*.jsonl          readers' lines -> RUN/all.jsonl (privacy filter,
                                         corrections, duplicates across readers)
  DPB_YEAR=1917 ../dpb/parse.py RUN RUN/all.jsonl
  corner.py --batch (chunks, --json) -> RUN/corner.json ; ../dpb/numbers.py RUN
  DPB_YEAR=1917 DPB_VOL=<item> DPB_SOURCE=edwards-abstract \
      DPB_TITLE="McCord's Edwards Abstract from Records" ../dpb/place.py RUN edwards-1917 OUT.json
  vol.py finish OUT.json RUN            restyle the findings (record, citation, kind),
                                         the number-alteration rule, held facts, repeats of
                                         what the page already carries -> RUN/plan.json
  vol.py publish OUT.json RUN PR        one entry per parcel on its page; marks the findings

Env: EDW_YEAR (the volume year, default DPB_YEAR), EDW_VOL (the item id).
Run from the repository root.
"""
import datetime, json, os, re, sys
from collections import defaultdict

sys.path.insert(0, "research/tools")
YEAR = int(os.environ.get("EDW_YEAR") or os.environ.get("DPB_YEAR") or 1917)
VOL = os.environ.get("EDW_VOL") or os.environ.get("DPB_VOL") or \
    "mccords-edwards-abstract-from-records_1918-01-02_no-7731-no-8030"
TODAY = datetime.date.today().isoformat()
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]
FIRM = re.compile(r"\b(Co|Company|Corp|Corporation|Inc|Bros|Society|Church|Archbishop|"
                  r"Association|Assn|Bank|Hospital|University|College|School|"
                  r"Club|Lodge|Hotel|Investment|Realty|Railway|Railroad|Laundry|Federation|"
                  r"Council|Government|United States|City and County|Theatre|Theater|Library|"
                  r"Asylum|Y M C A|Y W C A|Benevolent|Mutual|Insurance|Brewing|Foundry|"
                  r"Congregation|Temple|Parish|Sisters|Fathers|Board of|Regents|Trustees of)\b")


def human(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS[int(m) - 1]} {y}"


def money(n):
    return f"${n:,}"


# ---------------------------------------------------------------- merge
def merge(run, files):
    rows, seen, dropped = [], {}, 0
    for p in files:
        for line in open(p):
            line = line.strip()
            if not line:
                continue
            d = json.loads(line)
            if d.get("_summary"):
                continue
            if d.get("correction"):
                # ../dpb/parse.py matches a correction by printed number, which this source
                # has none of: list them and apply by hand (RUN/corrections.jsonl)
                open(f"{run}/corrections.jsonl", "a").write(json.dumps(d, ensure_ascii=False) + "\n")
                continue
            own = (d.get("owner") or "").strip()
            if own and own != "private" and not FIRM.search(own):
                d["owner"] = "private"          # a reader let a person through
            # a misprinted year ("June 25, 16" in a June 1917 issue) is dated by the issue
            if d.get("dated") and d.get("issue_date"):
                gap = (datetime.date.fromisoformat(d["issue_date"]) - datetime.date.fromisoformat(d["dated"])).days
                if gap < -3 or gap > 150:
                    d["misprinted_date"] = d["dated"]
                    d["dated"] = None
            k = (d.get("record"), d.get("leaf"), d.get("location"), d.get("work"), d.get("cost"),
                 d.get("contractor"))
            if k in seen:                      # two readers read one continued list
                dropped += 1
                continue
            seen[k] = 1
            rows.append(d)
    # items are numbered per reader per leaf; renumber per leaf so keys are unique
    count = defaultdict(int)
    for d in sorted(rows, key=lambda d: (int(d["leaf"]), int(d.get("item") or 0))):
        count[d["leaf"]] += 1
        d["reader_item"] = d.get("item")
        d["item"] = str(count[d["leaf"]])
        if d.get("record") == "permit":
            d["contractor"] = None
    with open(f"{run}/all.jsonl", "w") as f:
        for d in rows:
            f.write(json.dumps(d, ensure_ascii=False) + "\n")
    print(len(rows), "rows;", dropped, "duplicates across readers dropped")


# ---------------------------------------------------------------- finish
TRADE = re.compile(r"^(plumbing|painting|steam|electric|marble|tile|lath|plaster|brick ?work|tinning|"
                   r"ornamental|leaded|carpent|mill|excavat|grading|cement|concrete work|steel|"
                   r"structural|iron|sewer|heating|ventilat|elevator|glass|glazing|roofing|sheet metal|"
                   r"terra cotta|automatic|sprinkler|wiring|hardware|wrecking|vacuum|furnace|oil burn)",
                   re.I)


def phrase(w):
    """Printed work -> a lower-case phrase in plain words."""
    s = (w or "").strip().rstrip(".,;")
    if not s:
        return None
    s = re.sub(r"\bbldgs?\b\.?", lambda m: "buildings" if m.group(0).startswith("bldgs") else "building", s, flags=re.I)
    s = re.sub(r"\bdwlgs?\b\.?", "dwelling", s, flags=re.I)
    s = re.sub(r"\bapts\b\.?", "apartments", s, flags=re.I)
    s = re.sub(r"\bres\b\.?", "residence", s, flags=re.I)
    s = re.sub(r"\bclass ([abc])\b", lambda m: "Class " + m.group(1).upper(), s, flags=re.I)
    words = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"]
    s = re.sub(r"\b1 ?(?:1/2|½)[- ]stor(y|ies)", "one-and-a-half-storey", s)
    s = re.sub(r"^(?:to )?(?:erect|build|construct)(?: and complete)? (?!a\b)", "", s, flags=re.I)
    s = re.sub(r"\b(\d{1,2})[- ]stor(y|ies)\b", lambda m: (words[int(m.group(1))] if int(m.group(1)) <= 10 else m.group(1)) + "-storey", s)
    s = re.sub(r"\bstory\b", "storey", s)
    s = re.sub(r"\band basement\b", "and basement", s)
    s = re.sub(r",? etc\.?", "", s)
    s = re.sub(r"\s+(?:on|for|in) (?:the )?(?:same|above)(?: bldg| building)?$", "", s, flags=re.I)
    return s[0].lower() + s[1:] if s else None


def article(p):
    head = p.split(" for ")[0].split(" with ")[0].strip()
    if re.match(r"^(a|an|the)\b", p) or (re.search(r"[a-rt-z]s$", head) and not re.search(r"(ss|us|is)$", head)):
        return p
    return ("an " if re.match(r"^(?!one)[aeiou]|^eight|^eleven", p) else "a ") + p


def name(n):
    """'J D Hannah' -> 'J. D. Hannah'; 'S F' -> 'San Francisco'; a firm's manager is dropped."""
    if not n:
        return n
    n = re.sub(r",\s*[A-Z][\w. ]*\b(manager|mgr|president|agent)\b\.?$", "", n)
    n = re.sub(r"\bS F\b", "San Francisco", n)
    n = re.sub(r"\b([A-Z])(?= [A-Z])", r"\1.", n)
    return re.sub(r"^The ", "the ", n)


def sentence(d, trade=False, same_arch=None):
    """One row in our own words; trade=True gives the short clause for a further contract."""
    w = phrase(d.get("work"))
    cost = d.get("cost")
    if d.get("record") == "permit":
        own = d.get("owner")
        own = name(own) if own and own != "private" else None
        who = f" to the {own}" if own and not own.startswith("the ") else (f" to {own}" if own else "")
        body = w if re.match(r"^(alter|repair|addition|add|raise|move|remodel|install|new|change|convert|reconstruct)", w or "", re.I) else article(w or "building")
        s = f"The Board of Public Works issued a building permit{who} on {human(d['dated'] or d['issue_date'])}, for {body}"
        return s + (f", estimated at {money(cost)}." if cost else ".")
    con = name(d.get("contractor"))
    if con in (None, "(owner)"):
        con = None
    arch = name(d.get("architect"))
    if trade:
        t = f"{con or 'day work'} for {phrase(d.get('work')) or 'further work'}" + (f", at {money(cost)}" if cost else "")
        return t + (f" (architect {arch})" if arch and arch != same_arch else "")
    m = re.match(r"^all work(?: except (.*?))? (?:for|on) (.*)$", w or "", re.I)
    if m:
        what = f"most of the work on {article(m.group(2))}" if m.group(1) else article(m.group(2))
    elif re.match(r"^(to )?(erect|build|construct)\b", w or "", re.I):
        what = article(re.sub(r"^(to )?(erect|build|construct)(ing)? ", "", w, flags=re.I))
    elif re.match(r"^(one|two|three|four|five|six|seven|eight|nine|ten|one-and)", w or ""):
        what = article(w)
    else:
        what = w or "building work"
    s = (f"{con} contracted for {what}" if con else f"A building contract was recorded for {what}")
    s += (f", at {money(cost)}." if cost else ".")
    if arch:
        s += f" The architect was {arch}."
    own = d.get("owner")
    if own and own != "private":
        own = name(own)
        s += f" The owner was {'the ' if not own.startswith('the ') else ''}{own}."
    return s


def page_entries(path):
    dj = path.strip("/") + "/data.json"
    if not os.path.exists(dj):
        return None
    return json.load(open(dj))


def near(a, b, days):
    try:
        da = datetime.date.fromisoformat(a[:10])
        db = datetime.date.fromisoformat(b[:10] if len(b) >= 10 else b[:7] + "-15")
    except ValueError:
        return False
    return abs((da - db).days) <= days


def surnames(n):
    n = re.sub(r"\b(Co|Company|Inc|Corp|Bros|& Sons?|& Co|and Co)\b\.?", "", n or "")
    return {t.lower() for t in re.findall(r"[A-Z][a-z]{3,}", n)}


def repeat_of(page, d, apath):
    """An entry already on the page that records the same contract or permit."""
    for e in page.get("historical_record") or []:
        src = e.get("source")
        srcs = src if isinstance(src, list) else [src]
        if any(str(s).startswith(f"edwards-abstract-{YEAR}") for s in srcs):
            continue
        if not near(d.get("dated") or d["issue_date"], e.get("date") or "", 75):
            continue
        t = (e.get("description") or "")
        tl = t.lower()
        names = surnames(d.get("contractor")) | surnames(d.get("architect"))
        if names and any(n in tl for n in names):
            return e
        if d.get("cost") and (money(d["cost"]) in t or f"{d['cost']}" in t.replace(",", "")):
            return e
        if d.get("record") == "permit" and re.search(r"permit", tl):
            return e
    return None


def finish(fp, run):
    data = json.load(open(fp))
    rows = json.load(open(f"{run}/rows.json"))
    by_key = {}
    for k, d in rows.items():
        by_key[(str(d["leaf"]), str(d["item"]))] = d
    plan = defaultdict(list)
    stats = defaultdict(int)
    for f in data["findings"]:
        x = f["extra"]
        leaf = f["citation"]["url"].split("/page/n")[1].split("/")[0]
        d = by_key[(leaf, str(x["item"]))]
        permit = d.get("record") == "permit"
        x.pop("section", None)
        x["leaf"] = int(leaf)
        x["read_from_page_image"] = True
        x["record"] = "building permit" if permit else "building contract"
        x["record_date"] = d.get("dated") or d["issue_date"]
        if permit:
            x.pop("contractor", None)
            if d.get("cost"):
                x["estimated_cost_usd"] = x.pop("cost_usd", d["cost"])
            if f["kind"] == "building contract":
                f["kind"] = "building permit"
        f["date"] = x["record_date"]
        what = "building permit issued" if permit else "building contract dated"
        f["citation"] = {
            "label": f"McCord's Edwards Abstract from Records, {YEAR} volume: {what} {human(x['record_date'])}",
            "url": f"https://archive.org/details/{VOL}/page/n{leaf}/mode/1up",
            "locator": ("Building Permits of the Valuation of $500 and Over Issued by the Board of Public Works"
                        if permit else "Miscellaneous Papers, Building Contracts") + f"; page image n{leaf} of the scanned volume",
        }
        f["raw"] = {"text": "Read from the page image (owner left out unless a firm or institution): "
                    + ("permit for " if permit else f"contractor {d.get('contractor') or 'none printed'}; architect {d.get('architect') or 'none'}; ")
                    + f"{d.get('work') or ''}; on {d.get('location') or '[not read]'}; "
                    + (f"estimated cost {d['cost']}." if permit and d.get("cost") else (f"total {d['cost']}." if d.get("cost") else "no price read."))}
        f["description"] = sentence(d)
        r = f["resolution"]
        if r["status"] != "resolved":
            stats["unresolved"] += 1
            continue
        # A street-number alteration names the building it altered only where the
        # building is shown standing and the job is a real one (the 1914 rule).
        p = d.get("parse") or {}
        if p.get("mode") == "number" and d.get("alteration") and (d.get("cost") or 0) < 2000:
            f["resolution"] = {"status": "unresolved", "checked_on": TODAY,
                               "note": f"The printed number joins parcel {r['apn']}, but an alteration under $2,000 at a street number is not published (the 1914 rule for this source)."}
            stats["small alteration"] += 1
            continue
        if p.get("mode") == "corner" and p.get("lot_printed") and not p.get("lot"):
            f["resolution"] = {"status": "unresolved", "checked_on": TODAY,
                               "note": "The record names a corner but describes an irregular lot by courses; a corner with no plain lot size is not placed by storeys alone."}
            stats["irregular corner"] += 1
            continue
        path = r.get("path")
        page = page_entries(path) if path else None
        if not page:
            f["resolution"] = {"status": "unresolved", "checked_on": TODAY,
                               "note": f"Placed on parcel {r['apn']} and read from the page image, but not published: the parcel has no page; held until another fact gives it one (research/AGENTS.md, Facts held for a page). {r['method']}"}
            x["placed_apn"] = r["apn"]
            stats["held"] += 1
            continue
        rep = repeat_of(page, d, path)
        if rep:
            f["publish"] = {"status": "declined", "pr": None,
                            "note": f"The page already records this {'permit' if permit else 'contract'} from another source ({rep.get('date')}: {rep.get('source')})."}
            stats["repeat"] += 1
            continue
        plan[path].append(f["id"])
        stats["publish"] += 1
    json.dump(data, open(fp, "w"), indent=1, ensure_ascii=False)
    json.dump(plan, open(f"{run}/plan.json", "w"), indent=1)
    print(dict(stats), len(plan), "pages")


# ---------------------------------------------------------------- publish
def publish(fp, run, pr):
    sys.path.insert(0, "research/tools")
    import pagejson
    data = json.load(open(fp))
    rows = json.load(open(f"{run}/rows.json"))
    by_key = {(str(d["leaf"]), str(d["item"])): d for d in rows.values()}
    plan = json.load(open(f"{run}/plan.json"))
    fid = {f["id"]: f for f in data["findings"]}
    n = 0
    for path, ids in sorted(plan.items()):
        fs = sorted((fid[i] for i in ids), key=lambda f: (f["date"], f["extra"]["record"] != "building contract"))
        dj = path.strip("/") + "/data.json"
        page, fmt = pagejson.load(dj)
        srcs = page.setdefault("sources", [])
        sids = []
        for f in fs:
            leaf = f["extra"]["leaf"]
            sid = f"edwards-abstract-{YEAR}-n{leaf}"
            kind = "building permits" if f["extra"]["record"] == "building permit" else "building contracts"
            if sid not in sids:
                sids.append(sid)
            if not any(s.get("id") == sid for s in srcs):
                srcs.append({"id": sid,
                             "name": f"McCord's Edwards Abstract from Records, {YEAR} volume, {kind} (San Francisco Public Library scan, page image n{leaf})",
                             "title": f"{kind.capitalize()}, page image n{leaf}",
                             "query": f["citation"]["url"], "retrieved": TODAY})
        con = [f for f in fs if f["extra"]["record"] == "building contract"]
        per = [f for f in fs if f["extra"]["record"] == "building permit"]
        row = lambda f: by_key[(str(f["extra"]["leaf"]), str(f["extra"]["item"]))]
        texts = []
        if con:
            whole = re.compile(r"^(all work|most of the work|(to )?(erect|build|construct)|(one|two|three|four|five|six|seven|eight|nine|ten|1|2|3|4|5|6|7|8|9)[- ](and[- ]a[- ]half[- ]|1/2[- ])?stor)", re.I)
            main = next((f for f in con if whole.match(row(f).get("work") or "")), None)
            if main is None and len(con) == 1:
                main = con[0]
            if main is not None:
                texts.append(main["description"])
                rest = [f for f in con if f is not main]
                arch = name(row(main).get("architect"))
            else:
                rest = con
                archs = {name(row(f).get("architect")) for f in con} - {None}
                arch = archs.pop() if len(archs) == 1 else None
            if rest:
                lead = (("Further contracts: " if len(rest) > 1 else "A further contract: ") if main is not None
                        else (f"Building contracts were recorded{' to the plans of ' + arch if arch else ''}: "))
                texts.append(lead + "; ".join(sentence(row(f), trade=True, same_arch=arch) for f in rest) + ".")
        for f in per:
            t = f["description"]
            if con:
                t = t.replace("The Board of Public Works issued a building permit", "The Board of Public Works issued the building permit", 1)
            texts.append(t)
        desc = " ".join(texts)
        kinds = {f["kind"] for f in fs}
        kind = fs[0]["kind"] if len(kinds) == 1 else ("alteration" if "alteration" in kinds and not any(k == "building contract" for k in kinds) and "building permit" not in kinds else
                                                     ("building contract" if con else "building permit"))
        entry = {"date": fs[0]["date"], "kind": kind, "description": desc,
                 "source": sids[0] if len(sids) == 1 else sids}
        hr = page.setdefault("historical_record", [])
        i = next((k for k, e in enumerate(hr) if (e.get("date") or "") > entry["date"]), len(hr))
        hr.insert(i, entry)
        pagejson.save(dj, page, fmt)
        n += 1
        for f in fs:
            f["publish"] = {"status": "published", "pr": pr}
            f["resolution"]["path"] = path
            f["resolution"]["method"] = f["resolution"]["method"] + (f" {len(fs)} entries of the volume describe this lot and are entered together." if len(fs) > 1 else "")
    for f in data["findings"]:
        if (f.get("publish") or {}).get("status") == "declined" and not f["publish"].get("pr"):
            f["publish"]["pr"] = pr                 # the repeats finish() declined
        if f["resolution"]["status"] == "resolved" and not f.get("publish"):
            f["publish"] = {"status": "declined", "pr": pr, "note": "Not entered on the page (left out at review)."}
        for k in [k for k in f.get("extra", {}) if k.startswith("_")]:
            del f["extra"][k]
    json.dump(data, open(fp, "w"), indent=1, ensure_ascii=False)
    open(f"{run}/pages.txt", "w").write("\n".join(p.strip("/") for p in sorted(plan)))
    print(n, "pages")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "merge":
        merge(sys.argv[2], sys.argv[3:])
    elif cmd == "finish":
        finish(sys.argv[2], sys.argv[3])
    elif cmd == "publish":
        publish(sys.argv[2], sys.argv[3], sys.argv[4])
