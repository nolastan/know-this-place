#!/usr/bin/env python3
"""The 1915 volume's findings, from ../dpb/place.py's output to the pages.

usage:
  publish-1915.py shape   RUN_DIR FINDINGS     # after place.py: permits, wording, citations
  publish-1915.py publish RUN_DIR FINDINGS PR  # after final.py and repeats.py: one entry per page

`shape` rewrites place.py's contract-shaped findings for a volume that prints
two lists: a permit becomes kind "building permit" with the Board's issue
date, every citation points at the 1915 item's page image, every entry gets
the 1914 batch's extra fields (leaf, record, record_date, contractors,
architect_as_printed, contract_usd / estimated_cost_usd), and the
description is rewritten in plain words. It also applies the 1914 run's
rules for alterations: a placed alteration under $2,000 is dropped, and
every placement with no page is held (one contract or permit does not earn
a page).

`publish` writes everything one parcel gets from the volume as ONE timeline
entry (contracts first, then the permit), with one source per page image,
and credits the architect / builder only from a whole-building contract on a
parcel whose roll year fits (final.py's `_credit` / `_builder`).
"""
import datetime, json, os, re, sys
sys.path.insert(0, "research/tools")
import pagejson

ITEM = "mccords-edwards-abstract-from-records_1915-01-04_no-7427-no-7129"
VOL = "1915"
TODAY = datetime.date.today().isoformat()
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]
NUM = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
       "eleven", "twelve"]


WHOLE = re.compile(r"^(all work|most of the work|(an? )?(one|two|three|four|five|six|seven|eight|\d)[- ](1/2[- ])?(and one-half[- ])?stor|erect)", re.I)


def human(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS[int(m) - 1]} {y}"


def money(n):
    return f"${n:,}"


def name(n):
    """'W D Henderson' -> 'W. D. Henderson'; firms keep their form."""
    if not n:
        return n
    n = re.sub(r"\b([A-Z])(?=\s)", r"\1.", n.strip())
    n = re.sub(r"\b([A-Z])$", r"\1.", n)
    return n


def work(w, permit):
    """The printed work in plain words, lower-case first."""
    s = (w or "").strip().rstrip(".,;")
    if not s:
        return None
    s = re.sub(r"\bbldgs\b\.?", "buildings", s, flags=re.I)
    s = re.sub(r"\bbldg\b\.?", "building", s, flags=re.I)
    s = re.sub(r"\bdwlgs?\b\.?", "dwelling", s, flags=re.I)
    s = re.sub(r"\bres\b\.?", "residence", s, flags=re.I)
    s = re.sub(r"\bapts\b\.?", "apartments", s, flags=re.I)
    s = re.sub(r"\bst\b\.?", "street", s)
    s = re.sub(r"\bav\b\.?", "avenue", s)
    s = re.sub(r"\bconc\b\.?", "concrete", s, flags=re.I)
    s = re.sub(r"\b(\d+)(?: 1/2|½)-stor(y|ies)", lambda m: f"{NUM[int(m.group(1))] if int(m.group(1)) < 13 else m.group(1)}-and-a-half-storey", s)
    s = re.sub(r"\b(\d+)-stor(y|ies)", lambda m: f"{NUM[int(m.group(1))] if int(m.group(1)) < 13 else m.group(1)}-storey", s)
    s = re.sub(r"\bstory\b", "storey", s)
    s = re.sub(r"\bclass \*?\"?([ABC])\"?", r"Class \1", s, flags=re.I)
    s = re.sub(r",? etc\.?", "", s)
    s = re.sub(r"\s+", " ", s)
    s = s[0].lower() + s[1:]
    s = re.sub(r"^(?:to )?(?:erect|build|construct)(?: and complete)? ", "", s)
    s = re.sub(r"\s+(?:on|for) (?:the )?(?:same|above)$", "", s)
    if permit:
        m = re.match(r"^(two|three|four|five|six|seven|eight|nine|ten|\d+) (.*)$", s)
        if m:
            return s
        if re.match(r"^(alter|alterations|repair|raise|move|add|addition|remodel|enlarge)", s):
            s = re.sub(r"^alter ", "alterations to ", s)
            s = re.sub(r"^repair ", "repairs to ", s)
            return s
        return art(s)
    m = re.match(r"^all work except (.*?) for (an? .*|(?:one|two|three|four|five|six|seven|eight)-.*)$", s)
    if m:
        return f"{art(m.group(2))} (all work except {m.group(1)})"
    m = re.match(r"^all work (?:for|on) (.*)$", s)
    if m:
        return art(m.group(1))
    return s


PLURAL = re.compile(r"\b(tenements|apartments|flats|dwellings|stores|garages|cottages|houses|residences|"
                    r"buildings|rooms|sheds|offices|shops|stables)\b(\s*\(.*\))?( with a basement)?$")


def art(obj):
    """An article where the object takes one: not before a plural or a count."""
    if re.match(r"^(a|an|the)\b", obj) or re.match(r"^\d", obj):
        return obj
    if PLURAL.search(obj) and not re.search(r"\bbuilding\b|\b(store|shop|dwelling|garage|residence) and ", obj):
        return obj
    return ("an " if re.match(r"^[aeiou]|^eight|^eleven", obj) and not obj.startswith("one") else "a ") + obj


def describe(f, d):
    permit = d["section"] == "permit"
    w = work(d.get("work"), permit)
    if not w:
        return None
    if permit:
        cost = ""
        if d.get("cost"):
            cost = f", estimated at {money(d['cost'])}" + (" each" if d.get("each") else "")
        s = f"The Board of Public Works issued a building permit for {w}{cost}."
    else:
        con = d.get("contractor")
        if con in ("(owner)", "Day's work", "day's work") or (con and (con.startswith("(") or d.get("contractor_at_owner_address"))):
            con = None
        cost = f", at {money(d['cost'])}" if d.get("cost") else ""
        new = re.match(r"^(an? |the )?(one|two|three|four|five|six|seven|eight|nine|ten|\w+-and-a-half)-storey", w)
        if con:
            verb = "contracted to put up" if new else "contracted for"
            s = f"{name(con)} {verb} {w}{cost}."
        else:
            s = f"A building contract was recorded for {w}{cost}."
        if d.get("architect"):
            s += f" The architect was {name(d['architect'])}."
    if d.get("owner") and d["owner"] != "private":
        s += f" Owner: {d['owner']}."
    return s


def shape(run, fp):
    rows = json.load(open(f"{run}/rows.json"))
    # "leaf:item" -> note: placements refused by hand after reading the image
    unres = json.load(open(f"{run}/unresolve.json")) if os.path.exists(f"{run}/unresolve.json") else {}
    data = json.load(open(fp))
    for f in data["findings"]:
        x = f["extra"]
        leaf = int(f["citation"]["url"].split("/page/n")[1].split("/")[0])
        key = f"{leaf}:{x['item']}"
        d = rows[key]
        permit = d["section"] == "permit"
        date = d["issue_date"] if permit else (d.get("dated") or d["issue_date"])
        if not re.match(r"^\d{4}-\d\d-\d\d$", date or ""):
            date = d["issue_date"]
        # "Sept 11, 14" among September 1915 contracts is a misprinted year:
        # a contract dated more than 120 days before it was filed is dated by its filing
        try:
            if (datetime.date.fromisoformat(d["issue_date"]) - datetime.date.fromisoformat(date)).days > 120:
                date = d["issue_date"]
        except ValueError:
            date = d["issue_date"]
        f["date"] = date
        alt = d.get("alteration")
        f["kind"] = "alteration" if alt else ("building permit" if permit else "building contract")
        desc = describe(f, d)
        f["description"] = desc or ("A building permit was issued: work not put into words." if permit
                                    else "A building contract was recorded: work not put into words.")
        rec = "building permit" if permit else "building contract"
        nx = {"leaf": leaf, "item": x["item"], "read_from_page_image": True, "record": rec,
              "work": d.get("work"), "record_date": date}
        if permit:
            if d.get("cost"):
                nx["estimated_cost_usd"] = d["cost"]
            if d.get("each"):
                nx["cost_is_each"] = True
        else:
            con = d.get("contractor")
            if con and not con.startswith("("):
                nx["contractors"] = [con]
            if d.get("architect"):
                nx["architect_as_printed"] = d["architect"]
            if d.get("cost"):
                nx["contract_usd"] = d["cost"]
            if d.get("recorded") and d.get("recorded") != date:
                nx["filed"] = d["recorded"]
        if d.get("owner") and d["owner"] != "private":
            nx["owner_firm"] = d["owner"]
        if d.get("uncertain"):
            nx["uncertain"] = d["uncertain"]
        for k in ("street_name", "street_type"):
            pass
        for k in ("cross_street_name", "corner_quad", "side", "direction", "offset_ft", "lot_ft",
                  "_pages", "_addresses", "_held", "_nowords"):
            if k in x:
                nx[k] = x[k]
        # repeats.py and final.py read these three
        if d.get("cost"):
            nx["cost_usd"] = d["cost"]
        if not permit and d.get("contractor") and not d["contractor"].startswith("(") and not d.get("contractor_at_owner_address"):
            nx["contractor"] = name(d["contractor"])
        if not permit and d.get("architect"):
            nx["architect"] = name(d["architect"])
        f["extra"] = nx
        sec = "Building Permits of the Valuation of $500 and Over" if permit else "Miscellaneous Papers, Building Contracts"
        what = (f"building permit issued {human(date)}" if permit else f"building contract dated {human(date)}")
        f["citation"] = {
            "label": f"McCord's Edwards Abstract from Records, {VOL} volume: {what}",
            "url": f"https://archive.org/details/{ITEM}/page/n{leaf}/mode/1up",
            "locator": f"{d['issue_date']}-n{leaf} : {sec}; page image n{leaf} of the scanned volume",
        }
        parts = []
        if permit:
            parts.append(f"permit for {d.get('work')}")
        else:
            if d.get("contractor"):
                parts.append(f"contractor {d['contractor']}")
            parts.append(f"architect {d.get('architect') or '-'}")
            parts.append(d.get("work") or "")
        parts.append(f"on {d.get('location')}")
        if d.get("cost"):
            parts.append(("estimated cost " if permit else "total ") + str(d["cost"]) + (" each" if d.get("each") else ""))
        if d.get("owner") and d["owner"] != "private":
            parts.append(f"owner {d['owner']}")
        f["raw"] = {"text": "Read from the page image (a private owner left out): " + "; ".join(parts) + ".",
                    "ocr_uncertain": bool(d.get("uncertain"))}
        r = f["resolution"]
        if r["status"] == "resolved":
            r["method"] = r["method"].replace("Location, work, names and cost were read from the page image.",
                                              "Location, work, names and cost were read from the page image of the 1915 volume.")
            if permit:
                r["method"] = r["method"].replace("a building contracted for in 1915", "a building the Board of Public Works permitted in 1915")
            pages = nx.get("_pages") or []
            if key in unres or x["item"] in unres:
                f["resolution"] = {"status": "unresolved", "checked_on": TODAY, "by_hand": True,
                                   "note": unres.get(key) or unres[x["item"]]}
                for k in ("_pages", "_addresses", "_held", "_nowords"):
                    nx.pop(k, None)
            elif alt and (d.get("cost") or 0) < 2000:
                f["resolution"] = {"status": "unresolved", "checked_on": TODAY,
                                   "note": f"Dropped: a slight alteration (under $2,000) on parcel {r['apn']}."}
                for k in ("_pages", "_addresses", "_held", "_nowords"):
                    nx.pop(k, None)
            elif not pages:
                f["resolution"] = {"status": "unresolved", "checked_on": TODAY,
                                   "note": f"Held for a page: placed on parcel {r['apn']}, which has none, and one {rec} does not earn one. {r['method']}"}
                nx["placed_apn"] = r["apn"]
                for k in ("_pages", "_addresses", "_held", "_nowords"):
                    nx.pop(k, None)
            elif not permit and not alt and WHOLE.match(d.get("work") or ""):
                nx["_credit"] = bool(d.get("architect"))
                nx["_builder"] = bool(nx.get("contractor"))
    json.dump(data, open(fp, "w"), indent=1, ensure_ascii=False)


def sid(f):
    return f"edwards-abstract-{VOL}-n{f['extra']['leaf']}"


def publish(run, fp, pr):
    data = json.load(open(fp))
    groups = {}
    for f in data["findings"]:
        r = f["resolution"]
        if r.get("status") != "resolved" or (f.get("publish") or {}).get("status"):
            continue
        groups.setdefault(r["path"], []).append(f)
    touched = []
    for path, fs in sorted(groups.items()):
        dj = path.strip("/") + "/data.json"
        if not os.path.exists(dj):
            print("NO PAGE", path, [f["id"] for f in fs])
            continue
        page, fmt = pagejson.load(dj)
        hr = page.setdefault("historical_record", [])
        srcs = page.setdefault("sources", [])
        tl = [f for f in fs if not f["extra"].get("_credit_only")]
        tl.sort(key=lambda f: (f["extra"]["record"] != "building contract", f["date"]))
        for f in fs:
            s = sid(f)
            if not any(x.get("id") == s for x in srcs):
                secs = {g["extra"]["record"] for g in fs if sid(g) == s}
                kind = "building contracts and permits" if len(secs) > 1 else ("building permits" if "building permit" in secs else "building contracts")
                srcs.append({"id": s,
                             "name": f"McCord's Edwards Abstract from Records, {VOL} volume, {kind} (San Francisco Public Library scan, page image n{f['extra']['leaf']})",
                             "title": f"{kind.capitalize()}, page image n{f['extra']['leaf']}",
                             "query": f"https://archive.org/details/{ITEM}/page/n{f['extra']['leaf']}/mode/1up",
                             "retrieved": TODAY})
        if tl:
            date = min(f["date"] for f in tl)
            parts = []
            for f in tl:
                s = f["description"]
                if f["extra"]["record"] == "building permit" and len(tl) > 1:
                    s = s.replace("The Board of Public Works issued a building permit for",
                                  f"The Board of Public Works issued the building permit on {human(f['date'])}, for")
                elif f["extra"]["record"] == "building permit":
                    s = s.replace("The Board of Public Works issued a building permit for",
                                  f"The Board of Public Works issued a building permit on {human(f['date'])} for")
                if f["extra"]["record"] == "building contract" and f["date"] != date:
                    s = f"On {human(f['date'])}, " + (s[0].lower() + s[1:] if s.startswith("A ") else s)
                parts.append(s)
            # the architect named once in the entry, like the owner below
            seen_arch = set()
            for i, f in enumerate(tl):
                a = f["extra"].get("architect")
                if a and a in seen_arch:
                    parts[i] = parts[i].replace(f" The architect was {a}.", "", 1)
                if a:
                    seen_arch.add(a)
            # an owner named once: "Owner: X." only the first time it is printed in the entry
            seen_own = set()
            for i, s in enumerate(parts):
                for o in re.findall(r" Owner: [^.]*?(?:Co|Inc|Corp|Ltd)?\.(?=$| )", s):
                    if o in seen_own:
                        parts[i] = parts[i].replace(o, "", 1)
                    seen_own.add(o)
            desc = " ".join(parts)
            kinds = {f["kind"] for f in tl}
            kind = ("building contract" if "building contract" in kinds else
                    "alteration" if "alteration" in kinds else "building permit")
            ids = []
            for f in tl:
                if sid(f) not in ids:
                    ids.append(sid(f))
            entry = {"date": date, "kind": kind, "description": desc,
                     "source": ids[0] if len(ids) == 1 else ids}
            i = next((k for k, e in enumerate(hr) if (e.get("date") or "") > date), len(hr))
            hr.insert(i, entry)
        b = page.get("building") or {}
        for f in fs:
            x = f["extra"]
            if x.get("_credit"):
                if x.get("architect") and not b.get("architect"):
                    b["architect"] = x["architect"]
                if x.get("_builder") and x.get("contractor") and not b.get("builder"):
                    b["builder"] = x["contractor"]
        if b:
            page["building"] = b
        pagejson.save(dj, page, fmt)
        touched.append(path.strip("/"))
        n = len(tl)
        for f in fs:
            f["publish"] = {"status": "published", "pr": pr}
            if f["extra"].get("_credit_only"):
                f["publish"]["note"] = "Only the architect credit was new: the page already dates this contract from another source, so no timeline entry was added."
            elif n > 1:
                f["resolution"]["method"] += f" {n} entries of the volume describe this lot and are entered together."
    for f in data["findings"]:
        for k in [k for k in f.get("extra", {}) if k.startswith("_")]:
            del f["extra"][k]
        for k in ("cost_usd", "contractor", "architect", "item"):
            f["extra"].pop(k, None)
    json.dump(data, open(fp, "w"), indent=1, ensure_ascii=False)
    open(f"{run}/pages.txt", "w").write("\n".join(sorted(touched)) + "\n")
    print(len(touched), "pages")


def hand(fp):
    """This run's decisions by hand, from fixes-1915.json: withheld placements,
    placements by name, and held rows on condominium pages (whose data.json has
    no APN, so place.py saw no page)."""
    fx = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixes-1915.json")))
    data = json.load(open(fp))
    for f in data["findings"]:
        r = f["resolution"]
        if f["id"] in fx.get("_withhold", {}) and r["status"] == "resolved":
            f["resolution"] = {"status": "unresolved", "checked_on": TODAY, "by_hand": True, "note": fx["_withhold"][f["id"]]}
            for k in [k for k in f["extra"] if k.startswith("_")]:
                del f["extra"][k]
        elif f["id"] in fx.get("_by_name", {}) and r["status"] == "resolved":
            r["method"] = fx["_by_name"][f["id"]] + " Location, work, names and cost were read from the page image of the 1915 volume."
        elif f["extra"].get("placed_apn") in fx.get("_condo_pages", {}) and r.get("note", "").startswith("Held for a page"):
            apn = f["extra"].pop("placed_apn")
            path = fx["_condo_pages"][apn]
            f["resolution"] = {"status": "resolved", "apn": apn, "path": path, "checked_on": TODAY, "by_hand": True,
                               "method": r["note"].split(" does not earn one. ", 1)[1] +
                               f" The parcel is the condominium lot of the page at {path}, whose data.json carries no single APN, so the placement tool did not find the page."}
    json.dump(data, open(fp, "w"), indent=1, ensure_ascii=False)


def near(fp):
    """Second repeat pass, after repeats.py: the weekly's copy of the same filing
    with another total or no contractor. A whole-building contract is a repeat of
    a whole-building contract on the page within 90 days; a permit, of a permit
    on the page within 45 days. Where the page has no architect and this one
    names one, it is kept for the credit only."""
    data = json.load(open(fp))
    D = lambda s: datetime.date.fromisoformat(s[:10])
    n = c = 0
    for f in data["findings"]:
        r = f["resolution"]
        if r["status"] != "resolved" or (f.get("publish") or {}).get("status") or f["extra"].get("_credit_only"):
            continue
        page = json.load(open(r["path"].strip("/") + "/data.json"))
        permit = f["extra"]["record"] == "building permit"
        whole = bool(WHOLE.match(f["extra"].get("work") or ""))
        if not permit and not whole:
            continue
        for e in page.get("historical_record", []):
            src = e.get("source")
            src = src if isinstance(src, str) else ", ".join(src or [])
            if src.startswith("edwards-abstract-1915"):
                continue
            try:
                gap = abs((D(e["date"]) - D(f["date"])).days)
            except (KeyError, ValueError):
                continue
            desc = e.get("description") or ""
            if permit:
                hit = gap <= 45 and re.search(r"\bpermit\b", desc, re.I) and not re.search(r"foundation", desc, re.I)
            else:
                hit = gap <= 90 and re.search(r"contract", desc, re.I) and re.search(r"all work|storey|-story|story", desc, re.I)
            if hit:
                arch = f["extra"].get("architect")
                if not permit and arch and not (page.get("building") or {}).get("architect") and f["extra"].get("_credit"):
                    f["extra"]["_credit_only"] = True
                    c += 1
                else:
                    f["publish"] = {"status": "declined",
                                    "note": f"The page already dates this {'permit' if permit else 'contract'} ({e['date']}) from {src}, with another total or none; not entered twice."}
                    n += 1
                break
    json.dump(data, open(fp, "w"), indent=1, ensure_ascii=False)
    print(n, "declined as near repeats;", c, "kept for the architect credit only")


if __name__ == "__main__":
    if sys.argv[1] == "shape":
        shape(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == "hand":
        hand(sys.argv[2])
    elif sys.argv[1] == "near":
        near(sys.argv[2])
    elif sys.argv[1] == "publish":
        publish(sys.argv[2], sys.argv[3], sys.argv[4])
