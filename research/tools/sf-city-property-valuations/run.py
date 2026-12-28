"""The city property valuation pipeline, for any edition that prints DATE BUILT.

    WORK=<dir> python3 run.py match    <edition>   # readers/*/rows.jsonl -> matched.json
    WORK=<dir> python3 run.py findings <edition>   # matched.json -> findings file (resolved/unresolved)
    WORK=<dir> python3 run.py classify <edition>   # tag resolved findings DUP / NEAR / NEW against the page -> review.txt
    WORK=<dir> python3 run.py decide   <edition>   # apply decisions/<batch>.json (wording, declines, conflicts)
               python3 run.py publish  <edition>   # write published findings onto their pages

<edition> is a key of EDITIONS. Readers transcribe with SPEC.md. Placement rule
(the dossier's): the page's parcel is on a printed block, its roll lot area is
within 3% of the printed land area, and the page names the building or its use;
or within 0.6% with no other page on the block within 3% (by_area_only, which
the decisions file must confirm or refuse after reading the page).
"""
import glob, json, os, re, sys

REPO = '/home/user/know-this-place'
sys.path.insert(0, REPO + '/research/tools')
EDITIONS = {
    '1934': dict(item='valuationofrealp1932sanf', asof='June 30, 1934',
                 where='the 1934 appraisement, bound third in the item after those of 1932 and 1933'),
    '1937': dict(item='valuationofrealp1937sanf', asof='June 30, 1937', where='the 1937 appraisement'),
}
TODAY = '2026-12-28'
STOP = {'school', 'high', 'junior', 'the', 'and', 'co', 'engine', 'truck', 'playground', 'branch', 'station',
        'street', 'of', 'no', 'elementary', 'elem', 'annex', 'grammar', 'primary', 'company', 'chemical',
        'house', 'former', 'old', 'new', 'building', 'bldg', 'reconstr', 'imp', 'val', 'department'}
DEPT = {'educ': ['school'], 'fire': ['fire'], 'police': ['police'], 'librar': ['librar'],
        'health': ['hospital', 'gov', 'office'], 'railway': ['industrial', 'gov'], 'public works': ['gov'],
        'water': ['gov', 'office']}

def blockkey(b):
    m = re.match(r'^(\d+)-?([A-Z]?)', b.strip().upper())
    return m.group(1).zfill(4) + m.group(2) if m else None

def area(s):
    try: return float(str(s).replace(',', '').strip())
    except Exception: return None

def work(): return os.environ.get('WORK', '.')

def match(ed):
    os.chdir(REPO)
    rows = []
    for f in sorted(glob.glob(f'{work()}/readers/*/rows.jsonl')):
        for l in open(f):
            l = l.strip()
            if not l: continue
            o = json.loads(l)
            if '_leaf' not in o: rows.append(o)
    rows.sort(key=lambda o: (o['leaf'],))
    pages = {}
    for f in glob.glob('san-francisco/**/data.json', recursive=True):
        d = json.load(open(f)); p = d.get('parcel') or {}
        a = p.get('apn') or d.get('apn')
        if not a: continue
        b = a[:4] + (a[4] if len(a) > 4 and a[4].isalpha() else '')
        pages.setdefault(b, []).append((a, '/' + os.path.dirname(f) + '/', json.dumps(d).lower(),
                                        p.get('lot_area_sqft'), p.get('property_class') or ''))
    for i, o in enumerate(rows):
        o['i'] = i
        words = [w for w in re.findall(r"[a-z]+", o['description'].lower().split(' / (')[0]) if w not in STOP and len(w) > 2]
        A = area(o.get('land_area')); cands = []; onblock = []
        for b in o.get('blocks') or []:
            for a, p, t, la, pc in pages.get(blockkey(b) or '', []):
                hit = [w for w in words if w in t]
                diff = abs(la - A) / A if (A and la) else None
                cls = any(k in pc.lower() for d, ks in DEPT.items() if d in o['department'].lower() for k in ks)
                onblock.append(dict(apn=a, path=p, lot=la, cls=pc, diff=diff, hit=hit, clsok=cls))
        o['onblock'] = onblock
        pick = None
        good = [c for c in onblock if c['diff'] is not None and c['diff'] < 0.03 and (c['hit'] or c['clsok'])]
        if good:
            pick = sorted(good, key=lambda c: (-len(c['hit']), c['diff']))[0]; pick['how'] = 'area+name'
        else:
            near = [c for c in onblock if c['diff'] is not None and c['diff'] < 0.03]
            if len(near) == 1 and near[0]['diff'] < 0.006:
                pick = dict(near[0], how='area only')
        o['pick'] = pick
    json.dump(rows, open(f'{work()}/matched.json', 'w'), indent=1)
    dated = [o for o in rows if o['dates_built']]
    print('rows', len(rows), 'dated', len(dated), 'dated with pages on block', sum(1 for o in dated if o['onblock']),
          'placed', sum(1 for o in dated if o['pick']), '(area only:', sum(1 for o in dated if o['pick'] and o['pick']['how'] == 'area only'), ')')

def name(o):
    n = re.split(r'\s*/\s*\(', o['description'])[0].replace(' / ', ' ').strip()
    n = re.sub(r'\s+', ' ', n)
    if 'librar' in o['department'].lower() and 'ibrary' not in n: n += ' Library'
    return n

def findings(ed):
    E = EDITIONS[ed]; batch = f'valuation-{ed}'
    rows = json.load(open(f'{work()}/matched.json')); F = []
    def add(o, date, kind, desc):
        f = {"id": f"{batch}-{len(F)+1:04d}", "date": date, "date_precision": "year", "kind": kind,
             "address_as_written": "Block " + ", ".join(o['blocks']) if o['blocks'] else "(no block printed)",
             "description": desc,
             "extra": {"assessor_block_as_recorded": blockkey(o['blocks'][0]) if o['blocks'] else None,
                       "department": o['department'], "dates_built_as_printed": o['dates_built'],
                       "construction_class": o.get('constr') or [], "land_area_sqft_as_printed": o.get('land_area'),
                       "building": name(o), "row": o['i']},
             "citation": {"label": f"Real Estate Department, City and County of San Francisco, Appraisement of Real Property Owned by the City and County of San Francisco, {E['asof']}",
                          "url": f"https://archive.org/details/{E['item']}/page/n{o['leaf']}/mode/1up",
                          "corpus_path": f"research/corpora/sf-city-property-valuations/{ed}",
                          "locator": f"{o['page']}, leaf n{o['leaf']} ({E['where']}; department: {o['department']})"},
             "raw": {"text": " | ".join(x for x in [", ".join(o['blocks']), o['description'], " ".join(o['dates_built']), " ".join(o.get('constr') or []), o.get('land_area') or ""] if x)},
             "confidence": "high" if not o.get('doubt') else "medium"}
        if o.get('doubt'): f['raw']['note'] = "Reader's note on the page image: " + o['doubt']
        if not f['extra']['assessor_block_as_recorded']: del f['extra']['assessor_block_as_recorded']
        p = o.get('pick')
        if p:
            f['resolution'] = {"status": "resolved", "apn": p['apn'], "path": p['path'], "checked_on": TODAY, "by_hand": True,
                "method": f"Assessor block {', '.join(o['blocks'])} as printed; the page's parcel is on that block and its lot area ({p['lot']:g} sq ft) matches the printed land area ({o['land_area']} sq ft) within "
                          + ("3%, and the page's own record names the same building or its use." if p['how'] == 'area+name' else "0.6%, the only parcel with a page on the block within 3% of it.")}
            if p['how'] == 'area only': f['extra']['area_only'] = True
        else:
            why = ("no assessor block printed" if not o['blocks'] else "no page on the printed block" if not o['onblock']
                   else "no page on the printed block has a lot area within 3% of the printed land area together with the building's name or use")
            f['resolution'] = {"status": "unresolved", "note": why + "; not placed."}
        F.append(f)
    for o in rows:
        bad = [d for d in o['dates_built'] if not re.fullmatch(r'\d{4}', d)]
        for k, d in enumerate(o['dates_built']):
            if not re.fullmatch(r'\d{4}', d): continue
            add(o, d, "construction", f"The {name(o)} building here was put up." if k == 0 else f"Another building or wing of the {name(o)} here was put up.")
        m = re.search(r'Reconstr\.?,?\s*(\d{4})\s*-\s*(\d{2,4})', o['description'])
        if m:
            y2 = m.group(2) if len(m.group(2)) == 4 else m.group(1)[:2] + m.group(2)
            add(o, f"{m.group(1)}–{y2}", "alteration", f"The {name(o)} building here was reconstructed.")
    out = f'{REPO}/research/findings/sf-city-property-valuations/{batch}.json'
    json.dump({"source_id": "sf-city-property-valuations", "batch": batch, "read_on": TODAY, "notes": "", "coverage": {}, "findings": F},
              open(out, 'w'), indent=1, ensure_ascii=False)
    print(out, len(F), 'findings,', sum(1 for f in F if f['resolution']['status'] == 'resolved'), 'resolved')

BUILD = re.compile(r'built|complet|construct|erect|contract|dedicat|opened|accepted|cornerstone|corner stone|put up|addition|wing|reconstruct|rebuilt|earthquake|strengthen|seismic|rehabilit|stood', re.I)
def classify(ed):
    P = f'{REPO}/research/findings/sf-city-property-valuations/valuation-{ed}.json'
    F = json.load(open(P)); out = open(f'{work()}/review.txt', 'w'); c = {}
    for f in F['findings']:
        r = f['resolution']
        if r['status'] != 'resolved': continue
        d = json.load(open(REPO + r['path'] + 'data.json'))
        yrs = []
        for e in d.get('historical_record') or []:
            m = re.match(r'(\d{4})', str(e.get('date', '')))
            t = (e.get('description') or '') + ' ' + (e.get('kind') or '')
            if m and BUILD.search(t): yrs.append((int(m.group(1)), t[:150]))
        y = int(f['date'][:4])
        if f['kind'] == 'alteration':
            dup = [e for e in yrs if e[0] in (1933, 1934, 1935, 1936) and re.search('reconstr|repair|earthquake|strength|rehab', e[1], re.I)]
            near = []
        else:
            dup = [e for e in yrs if abs(e[0] - y) <= 1]
            near = [e for e in yrs if 2 <= abs(e[0] - y) <= 4]
        later = [e for e in yrs if e[0] > int(ed) and re.search(r'built|put up|construct|complet|new|replac|erect', e[1], re.I)]
        f['_tag'] = 'DUP' if dup else ('NEAR' if near else 'NEW')
        c[f['_tag']] = c.get(f['_tag'], 0) + 1
        print(f['_tag'], f['id'][-4:], r['path'][15:], ('AREA-ONLY ' if f['extra'].get('area_only') else '') + '|', f['description'], '| printed', f['extra']['dates_built_as_printed'], file=out)
        for e in (dup or near)[:2]: print('      =', e, file=out)
        for e in later[:3]: print('      later', e, file=out)
    json.dump(F, open(P, 'w'), indent=1, ensure_ascii=False)
    print(c)

def decide(ed):
    P = f'{REPO}/research/findings/sf-city-property-valuations/valuation-{ed}.json'
    D = json.load(open(f'{REPO}/research/tools/sf-city-property-valuations/decisions/valuation-{ed}.json'))
    F = json.load(open(P)); n = 0
    for f in F['findings']:
        k = f['id'][-4:]; tag = f.pop('_tag', None)
        if k in D.get('unplace', {}):
            f['resolution'] = {"status": "unresolved", "checked_on": TODAY, "note": D['unplace'][k]}
            f.pop('publish', None); continue
        if f['resolution']['status'] != 'resolved': continue
        if k in D.get('publish', {}):
            f['kind'], f['description'] = D['publish'][k]
            if k in D.get('conflict', {}): f['conflict'] = D['conflict'][k]
            f['publish'] = {"status": "published", "pr": D.get('pr', 'PRNUM')}; n += 1
        elif k in D.get('decline', {}):
            f['publish'] = {"status": "declined", "note": D['decline'][k]}
        else:
            assert tag in ('DUP',), (k, tag, f['description'])
            f['publish'] = {"status": "declined", "note": "The page already dates this work within a year."}
    json.dump(F, open(P, 'w'), indent=1, ensure_ascii=False)
    print(n, 'to publish')

def publish(ed):
    import pagejson
    os.chdir(REPO)
    E = EDITIONS[ed]; SID = f'sf-city-property-valuations-{ed}'
    SRC = {"id": SID, "name": f"Appraisement of Real Property Owned by the City and County of San Francisco, {E['asof']} (Real Estate Department)",
           "label": "Real Estate Department, City and County of San Francisco, San Francisco Public Library (Internet Archive)",
           "query": f"https://archive.org/details/{E['item']}", "retrieved": TODAY}
    def year(s):
        m = re.search(r"\d{4}", str(s)); return int(m.group()) if m else None
    F = json.load(open(f'research/findings/sf-city-property-valuations/valuation-{ed}.json')); touched = []
    for f in F['findings']:
        if f.get('publish', {}).get('status') != 'published': continue
        path = f['resolution']['path'].strip('/') + '/data.json'
        page, fmt = pagejson.load(path)
        hr = page.setdefault('historical_record', [])
        entry = {"date": f['date'], "kind": f['kind'], "description": f['description'], "source": SID}
        if any(e.get('description') == entry['description'] for e in hr): continue
        y = year(f['date']); pos = len(hr)
        for i, e in enumerate(hr):
            ey = year(e.get('date'))
            if ey and ey > y: pos = i; break
        hr.insert(pos, entry)
        if not any(s.get('id') == SID for s in page.get('sources', [])): page.setdefault('sources', []).append(SRC)
        if f.get('conflict'):
            u = page.setdefault('unknowns', [])
            if f['conflict'] not in u: u.append(f['conflict'])
        pagejson.save(path, page, fmt); touched.append(path.rsplit('/', 1)[0])
    print('\n'.join(sorted(set(touched))))

if __name__ == '__main__':
    {'match': match, 'findings': findings, 'classify': classify, 'decide': decide, 'publish': publish}[sys.argv[1]](sys.argv[2])
