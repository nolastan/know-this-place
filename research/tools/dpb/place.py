#!/usr/bin/env python3
"""Decide placements from corner.py --json output and write the findings file.

usage: DPB_YEAR=1910 DPB_VOL=dailypacificbuil1910fwdo place.py RUN_DIR BATCH_NAME OUT_FINDINGS
(defaults: 1908, dailypacificbui91908fwdo)
reads RUN_DIR/rows.json, RUN_DIR/corner.json, RUN_DIR/numbers.json (optional),
RUN_DIR/overrides.json (optional: item -> {description, decision...})
"""
import json, re, sys, os, glob

RUN, BATCH, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
rows = json.load(open(f"{RUN}/rows.json"))
corner = json.load(open(f"{RUN}/corner.json"))
numbers = json.load(open(f"{RUN}/numbers.json")) if os.path.exists(f"{RUN}/numbers.json") else {}
over = json.load(open(f"{RUN}/overrides.json")) if os.path.exists(f"{RUN}/overrides.json") else {}
import datetime
TODAY = datetime.date.today().isoformat()
YEAR = int(os.environ.get("DPB_YEAR", "1908"))
VOL = os.environ.get("DPB_VOL", "dailypacificbui91908fwdo")
# Another source read with the same brief and engine (the Edwards Abstract's
# 1906 contracts): its source id and the title its citations carry.
SOURCE = os.environ.get("DPB_SOURCE", "daily-pacific-builder")
TITLE = os.environ.get("DPB_TITLE", "Daily Pacific Builder")
# Numbers printed after the 1909 renumbering are today's numbers unless the
# street was renumbered later; before it, a number is only taken for a new
# building the roll dates to the contract (the lot carries what was built).
POST_RENUMBERING = YEAR >= 1910

by_item = {}
for c in corner:
    it = c["id"].split("|")[0]
    by_item.setdefault(it, []).append(c)

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August",
          "September", "October", "November", "December"]


def human_date(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS[int(m) - 1]} {y}"


def money(n):
    return f"${n:,}"


NUMW = {"one": "one", "two": "two", "three": "three", "four": "four", "five": "five",
        "six": "six", "seven": "seven", "eight": "eight"}


def work_phrase(w):
    """Printed work -> a phrase in our own words, or None when it can't be put into words."""
    if not w:
        return None
    s = w.strip().rstrip(".,")
    s = re.sub(r"\bdwlgs?\b\.?", "dwelling", s, flags=re.I)
    s = re.sub(r"\bbldg\b\.?", "building", s, flags=re.I)
    s = re.sub(r"\bres\b\.?", "residence", s, flags=re.I)
    s = re.sub(r"\b(\d)-stor", lambda m: ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"][int(m.group(1))] + "-stor", s)
    s = re.sub(r"(\w)[- ]stor(y|ies)\b", lambda m: m.group(1) + "-storey", s, flags=re.I)
    s = re.sub(r"\bstor(y|ies)\b", lambda m: "storey" if m.group(1) == "y" else "storeys", s, flags=re.I)
    s = re.sub(r"\b(\w+-storey) and (?:rough )?basement (.*?)(,|$)", r"\1 \2 with a basement\3", s)
    s = re.sub(r"\band basement\b", "with a basement", s)
    s = re.sub(r"\b\w+ \[(\w+)\]", r"\1", s)          # a reader's "[correction]" of the word before it
    s = re.sub(r"\s*\[[^\]]*\]", "", s)
    s = re.sub(r"^to (alter|repair|raise|move|remodel|reconstruct|rebuild|complete) ", r"\1 ", s, flags=re.I)
    s = re.sub(r"^(?:to )?(?:erect|build|construct)(?: and complete)? ", "", s, flags=re.I)
    s = re.sub(r"^repair ", "repairs to ", s, flags=re.I)
    s = re.sub(r",? etc\.?", "", s)
    s = s.replace('Class "C"', "Class C").replace('Class "A"', "Class A").replace('Class "B"', "Class B")
    s = re.sub(r"\s+(on|for) (the )?above( building)?$", "", s, flags=re.I)
    s = re.sub(r",?\s+(?:on|for|in) (?:the )?(?:same|building|bldg)$", "", s, flags=re.I)   # 1906: "brick work for same"
    low = s[0].lower() + s[1:]
    m = re.match(r"^all work except .*? (?:for|on) (.*)$", low, re.I)
    if m:
        return "most of the work on " + article(m.group(1))
    if re.match(r"^all work except", low, re.I):
        return "most of the work on the building"
    m = re.match(r"^all work (?:for|on) (.*)$", low, re.I)
    if m:
        return article(m.group(1))
    m = re.match(r"^(?:alter|alterations?)(?: (?:to|on|in|for))? (.*)$", low, re.I)
    if m and not re.match(r"^alterations and", low):
        return "alterations to " + article(m.group(1))
    m = re.match(r"^add (.*)$", low, re.I)
    if m:
        return "adding " + m.group(1)
    m = re.match(r"^(.*?) (for|on) (.*)$", low)
    if m and re.match(r"^(one|two|three|four|five|six|seven|eight|nine|ten)[- ]", m.group(3)):
        return f"{m.group(1)} {m.group(2)} {article(m.group(3))}"
    if re.match(r"^(one|two|three|four|five|six|seven|eight|nine|ten)\b", low):
        return article(low)
    return low


def article(obj):
    if re.match(r"^(a|an|the)\b", obj):
        return obj
    if re.search(r"\b(flats|stores|buildings|dwellings|cottages|houses|apartments)\b( with a basement)?$", obj) and not re.search(r"\bbuilding\b", obj):
        return obj
    if re.search(r"(frame|Class [ABC]|brick|concrete)$", obj):
        obj += " building"
    return ("an " if re.match(r"^[aei]|^o(?!ne)|^eight|^eleven", obj) else "a ") + obj


def credit_sentence(d):
    arch = d.get("architect")
    con = d.get("contractor")
    if con in ("(owner)", "Day's work", None) or (con and d.get("contractor_at_owner_address") and not firm(con)):
        con = None
    parts = []
    many = bool(con and re.search(r" and | & ", con) and not firm(con))
    amany = bool(arch and re.search(r" and | & ", arch) and not firm(arch))
    if arch and con and arch == con:
        parts.append(f"{arch} was named as architect and contractor.")
    elif arch and con:
        parts.append(f"{arch} {'were' if amany else 'was'} named as architect{'s' if amany else ''} and {the(con)} as contractor{'s' if many else ''}.")
    elif arch:
        parts.append(f"{arch} {'were' if amany else 'was'} named as architect{'s' if amany else ''}.")
    elif con:
        parts.append(f"{cap(the(con))} {'were' if many else 'was'} named as contractor{'s' if many else ''}.")
    own = d.get("owner")
    if own and own != "private":
        parts.append(f"{cap(the(own))} was listed as owner.")
    return " ".join(parts), arch, con


def firm(n):
    if re.search(r"&\s*Sons?\b", n or ""):
        return True
    return bool(re.search(r"\b(Co\.?|Company|Inc\.?|Bros\.?|Brothers|& Son|& Sons|Corporation|Works|Mill)\b", n or ""))


def the(n):
    if re.search(r"\b(Co\.?|Company|Corporation|Works|Society|Church|Archbishop|Association|Hospital|Mill)\b", n) \
            and not re.match(r"^(The|the)\b", n) and not re.match(r"^[A-Z]\. ", n) and not re.search(r"\bBros\b", n):
        return "the " + n
    return n


def cap(s):
    return s[0].upper() + s[1:]


def describe(d, contracted):
    w = work_phrase(d.get("work"))
    if not w:
        return None
    verb = "recorded" if contracted else "reported"
    cost = f", at {money(d['cost'])}" if d.get("cost") else ""
    s = (f"A building contract was recorded for {w}{cost}." if contracted
         else f"Building work was reported for {w}{cost}.")
    cs, _, _ = credit_sentence(d)
    return (s + " " + cs).strip()


def plain_or_small(d):
    w = (d.get("work") or "").lower()
    if d.get("architect"):
        return False
    if (d.get("cost") or 0) >= 10000:
        return False
    if re.search(r"\b(store|warehouse|hotel|church|factory|garage|stable|school|hall|theat|office|"
                 r"apartment|lodging|rooming|bank|club|hospital|laundry|shop|plant|foundry|mill)\b", w) \
            and (d.get("cost") or 0) >= 2500:
        return False
    return True


def decide(it, d):
    """-> (status, apn or None, cand or None, method, note)"""
    p = d["parse"]
    unc = set(d.get("uncertain") or [])
    if "location" in unc:
        return ("unresolved", None, None, None, "The location could not be read with confidence from the page image.")
    if p["mode"] is None:
        why = p.get("why", "")
        if why.startswith("street not in EAS"):
            return ("unresolved", None, None, None, "A street in the location has no sf-eas-addresses row under the name read.")
        return ("unresolved", None, None, None, "The location was not placed (no offset printed, a block only, a lot described by courses, or a form not read).")
    if p["mode"] == "number":
        n = numbers.get(it)
        if not n or not n.get("apn"):
            return ("unresolved", None, None, None, "The printed street number has no sf-eas-addresses row today.")
        y = int(n.get("year") or 0)
        if POST_RENUMBERING:
            if d["alteration"]:
                if 0 < y <= YEAR:
                    return ("place", n["apn"], n, f"The printed street number, {p['number']} {p['street'][0]}, matches parcel {n['apn']} in sf-eas-addresses (the number was printed after the 1909 renumbering); the roll dates the building {y}, which is before the work. Location, work, names and cost were read from the page image.", None)
                return ("unresolved", None, None, None, f"The printed number joins parcel {n['apn']}, but the roll year ({y or 'none'}) is not before the work, so the building altered is not shown to be standing.")
            if YEAR - 1 <= y <= YEAR + 3:
                return ("place", n["apn"], n, f"The printed street number, {p['number']} {p['street'][0]}, matches parcel {n['apn']} in sf-eas-addresses (the number was printed after the 1909 renumbering); the roll dates the building {y}, which fits a building contracted for in {YEAR}. Location, work, names and cost were read from the page image.", None)
            return ("unresolved", None, None, None, f"The printed number joins parcel {n['apn']}, but the roll year ({y or 'none'}) does not fit a new building of {YEAR}.")
        if d["alteration"]:
            return ("unresolved", None, None, None, f"The printed number joins parcel {n['apn']} in sf-eas-addresses, but a {YEAR} number is not today's number until a check says so (1909 renumbering), and an alteration gives no year to test.")
        if YEAR - 1 <= y <= YEAR + 3:
            return ("place", n["apn"], n, f"The printed number {p['number']} {p['street'][0]} joins parcel {n['apn']} in sf-eas-addresses; the roll dates the building {y}, which fits a new building contracted in {YEAR}, so the number did not move in 1909 or the lot carries the building contracted for.", None)
        return ("unresolved", None, None, None, f"The printed number joins parcel {n['apn']}, but the roll year ({y or 'none'}) does not fit a new building of {YEAR} (1909 renumbering).")
    cands = []
    errs = []
    for c in by_item.get(it, []):
        if c.get("error"):
            errs.append(c["error"])
        for x in c["candidates"]:
            cands.append(x)
    if not by_item.get(it):
        return ("unresolved", None, None, None, "Not run.")
    if not cands and errs and len(errs) == len(by_item[it]):
        return ("unresolved", None, None, None, "The two streets do not cross today under the names read.")
    ok = []
    for x in cands:
        if not x.get("year_ok"):
            continue
        if x.get("side_ok") is False or x.get("centreline_ok") is False:
            if not (p["mode"] == "corner" and x.get("on_both_streets") and x.get("centreline_ok") is not False):
                continue
        if p["mode"] == "line":
            if x.get("offset_ok") is not True:
                continue
        else:  # corner
            if not p.get("lot"):
                if not x.get("on_both_streets"):
                    continue
                if x.get("storeys_ok") is not True:
                    continue
                if x.get("stories") and storeys(d) and abs(float(x["stories"]) - storeys(d)) > 0.1:
                    continue
            else:
                if not (x.get("on_both_streets") or (x.get("side_ok") and x.get("centreline_ok"))):
                    continue
        ok.append(x)
    apns = sorted({x["apn"] for x in ok})
    if len(apns) == 1:
        x = ok[0]
        st = storeys(d)
        if st and x.get("stories") and float(x["stories"]) > 0 and abs(float(x["stories"]) - st) >= 2:
            return ("held", x["apn"], x, None, f"Placed on parcel {x['apn']} and held back: the roll gives {int(float(x['stories']))} storeys, the record {st}.")
        return ("place", x["apn"], x, method_text(d, x), None)
    if len(apns) > 1:
        return ("unresolved", None, None, None, f"More than one parcel fits ({', '.join(apns)}); not chosen between.")
    if cands:
        return ("unresolved", None, None, None, "No parcel at that place fits on lot line, side of the street and roll year together.")
    return ("unresolved", None, None, None, "No parcel at that place fits the record's lot or offset and roll year.")


def storeys(d):
    w = d.get("work") or ""
    m = re.search(r"\b(one|two|three|four|five|six|seven|eight|nine|ten|\d+)(?: and one-half)?[- ]stor", w, re.I)
    if not m:
        return None
    t = m.group(1).lower()
    W = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10}
    return W.get(t) or (int(t) if t.isdigit() else None)


def method_text(d, x):
    p = d["parse"]
    a, b = p["a"][0], p["b"][0]
    yr = x.get("year")
    tail = (f"the roll dates the building {yr}, which fits " +
            (f"an alteration to a building standing in {YEAR}" if d["alteration"] else f"a building contracted for in {YEAR}"))
    notes = "; ".join(n for n in (p["a"][3], p["b"][3]) if n)
    notes = f" ({notes})" if notes else ""
    if p["mode"] == "line":
        lot = ""
        if p.get("lot"):
            lot = f", and its lot of {p['lot_printed']} matches the roll's {x['lot_area']:,.0f} sq ft within 4%"
        fr = x.get("front")
        frs = f" (measured frontage {fr[0]}-{fr[1]} ft)" if fr else ""
        return (f"The record puts the lot on the {p['side']} line of {a}, {p['offset']:g} feet {p['dir']} of {b}{notes}. "
                f"Measured on the DPW centrelines and today's parcel shapes with corner.py, parcel {x['apn']} is the only one whose frontage starts there{frs} on that side of the street{lot}; "
                f"{tail}. Location, work, names and cost were read from the page image.")
    lot = ""
    if p.get("lot"):
        lot = f"; its lot of {p['lot_printed']} matches the roll's {x['lot_area']:,.0f} sq ft within 4%"
    else:
        lot = f"; the corner lot, addressed on both streets, with the {int(float(x['stories']))} storeys the record gives"
    return (f"The record names the {p['quad']} corner of {a} and {b}{notes}. Parcel {x['apn']} is the only one at that corner that fits with corner.py{lot}; "
            f"{tail}. Location, work, names and cost were read from the page image.")


def main():
    findings = []
    n = 0
    stats = {}
    for it, d in sorted(rows.items(), key=lambda kv: (int(kv[1]["leaf"]), int(re.sub(r"\D", "", kv[1]["item"]) or 0))):
        n += 1
        o = over.get(it, {})
        status, apn, x, method, note = decide(it, d)
        if o.get("decision"):
            status, note = o["decision"], o.get("note", note)
            if status == "unresolved":
                apn, x = None, None
        # From 1910 everything under "Building Contracts" is a recorded contract;
        # the small ones print no filing date and are dated by the issue.
        contracted = bool(d.get("filed") or d.get("dated")) or YEAR >= 1910
        date = d.get("filed") or d.get("dated") or d["issue_date"]
        desc = o.get("description") or describe(d, contracted)
        cs, arch, con = credit_sentence(d)
        p = d["parse"]
        pit = d["item"]
        raw = f"({pit}) {d.get('work') or ''}. {d.get('location') or '[location not read]'}."
        if d.get("owner") and d["owner"] != "private":
            raw += f" Owner - {d['owner']}."
        if arch:
            raw += f" Architect - {arch}."
        if con:
            raw += f" Contractor - {con}."
        elif d.get("contractor") == "Day's work":
            raw += " Day's work."
        if d.get("cost"):
            raw += f" ${d['cost']}."
        if d.get("filed"):
            raw += f" Filed {human_date(d['filed'])}"
        elif d.get("dated"):
            raw += f" Dated {human_date(d['dated'])}"
        f = {
            "id": f"{BATCH}-{n:04d}",
            "date": date,
            "date_precision": "day",
            "kind": "alteration" if d["alteration"] else "building contract",
            "address_as_written": d.get("location") or "",
            "description": desc or "A building contract was recorded: work not put into words.",
            "extra": {"section": "Building Contracts",
                      "record": "recorded contract" if contracted else "reported contract",
                      "item": pit},
            "citation": {
                "label": f"{TITLE}, {human_date(d['issue_date'])}",
                "url": f"https://archive.org/details/{VOL}/page/n{d['leaf']}/mode/1up",
                "corpus_path": f"research/corpora/{SOURCE}/{VOL}/page/n{d['leaf']}.jpg",
                "locator": f"{d['issue_date']}-n{d['leaf']} : item ({pit}), Building Contracts",
            },
            "raw": {"text": raw.strip(),
                    "ocr_uncertain": bool(d.get("uncertain")),
                    "note": "Transcribed from the page image in short form (the OCR of these columns is unusable): the work, the location, the architect and contractor, the cost and the filing date. An owner who is a private person was not written down."},
            "confidence": "high" if status == "place" else "low",
        }
        if d.get("cost"):
            f["extra"]["cost_usd"] = d["cost"]
        if arch:
            f["extra"]["architect"] = arch
        if con:
            f["extra"]["contractor"] = con
        if d.get("owner") and d["owner"] != "private":
            f["extra"]["owner_firm"] = d["owner"]
        if d.get("corrected_by"):
            f["extra"]["corrected_by"] = d["corrected_by"]
        if p.get("mode") in ("line", "corner"):
            f["street_name"] = p["a"][0]
            if p["a"][1]:
                f["street_type"] = p["a"][1]
            f["extra"]["cross_street_name"] = p["b"][0]
            if p["mode"] == "corner":
                f["extra"]["corner_quad"] = p["quad"]
            else:
                f["extra"]["side"] = p["side"]
                f["extra"]["direction"] = p["dir"]
                if p.get("offset") is not None:
                    f["extra"]["offset_ft"] = p["offset"]
            if p.get("lot"):
                f["extra"]["lot_ft"] = p["lot"]
        if status == "place":
            pages = x.get("pages") or []
            f["extra"]["_pages"] = pages
            f["extra"]["_addresses"] = x.get("addresses") or []
            f["resolution"] = {"status": "resolved", "apn": apn, "method": method,
                               "checked_on": TODAY, "by_hand": True}
            if pages:
                f["resolution"]["path"] = "/" + pages[0] + "/"
            f["extra"]["_held"] = (not pages) and plain_or_small(d)
            if not desc:
                f["extra"]["_held"] = True
                f["extra"]["_nowords"] = True
        elif status == "held":
            # a storey conflict on a parcel that already has a page has been judged here;
            # say so, or check.py --held lists it as overdue for every later run
            if x.get("pages"):
                note += (" Read once the parcel had a page: kept back, since the roll's building"
                         " is not the one the record describes (rebuilt, or the wrong lot).")
            f["resolution"] = {"status": "unresolved", "checked_on": TODAY, "note": note}
            f["extra"]["placed_apn"] = apn
        else:
            f["resolution"] = {"status": "unresolved", "checked_on": TODAY, "note": note}
        stats[status] = stats.get(status, 0) + 1
        findings.append(f)
    json.dump({"source_id": SOURCE, "batch": BATCH, "read_on": TODAY, "notes": "",
               "coverage": {"unit": "contracts", "examined": n}, "findings": findings},
              open(OUT, "w"), indent=1, ensure_ascii=False)
    print(stats)


if __name__ == "__main__":
    main()
