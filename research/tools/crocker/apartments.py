#!/usr/bin/env python3
"""Crocker-Langley / Polk's directories: classified Apartment and Hotel lists.

Committed so the next run does not rebuild it (the 1910-1949 scripts were kept
in /mnt/project-files and lost with their container).

    python3 research/tools/crocker/apartments.py parse    # -> scratch entries.jsonl
    python3 research/tools/crocker/apartments.py match --era 1916-1918 --out cand-1916-1918.json
    python3 research/tools/crocker/apartments.py match --era 1916-1918 --section hotels --out hot-1916-1918.json
    python3 research/tools/crocker/apartments.py merge cand-*.json --out merged.json
    python3 research/tools/crocker/curate.py merged.json <batch> <pr> [--write]

`parse` cuts each item's list by the line range in ITEMS (found by hand: the
list heading to the next classified heading), and reads `Name number street`
entries. `match` groups the items of an era, keeps entries whose name, number
and street read the same in at least two of them, and matches the number and
street to an existing page exactly. It drops pages the roll dates after the
era's first year minus one (the directory was canvassed the year before), and
pages whose data.json already carries the name. What it writes is a candidate
list to read by hand, not findings.
"""
import argparse, json, os, re, sys, collections

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
CORPUS = os.path.join(ROOT, 'research/corpora/crocker-langley-directories')

# item, year printed on the directory, section, first line, last line (1-based, inclusive-exclusive)
ITEMS = [
    ('crockerlangleysa1913sanfrich', 1913, 'apartments', 540901, 541997),
    ('crockerlangleysa1914sanfrich', 1914, 'apartments', 620995, 622245),
    ('crockerlangleysa1916sanfrich', 1916, 'apartments', 613962, 616477),
    ('crockerlangleysa1917sanf',     1917, 'apartments', 608182, 610150),
    ('crockerlangleysa1918sanfrich', 1918, 'apartments', 573361, 575372),
    ('crockerlangleysa1923rlporich', 1923, 'apartments', 589986, 592450),
    ('crockerlangleysa0000vari_s0a0', 1925, 'apartments', 796490, 798498),
    ('polkscrockerlang1930dire', 1930, 'apartments', 796165, 798785),
    ('polkscrockerlang1931dire', 1931, 'apartments', 747756, 750499),
    ('polkscrockerlang1932dire', 1932, 'apartments', 755788, 758383),
    ('polkscrockerlang1933dire', 1933, 'apartments', 659930, 662459),
    ('polkscrockerlang1938dire', 1938, 'apartments', 903897, 906397),
    ('polkscrockerlang1939dire', 1939, 'apartments', 786407, 789104),
    ('polkscrockerlang1940dire', 1940, 'apartments', 802927, 805517),
    # the classified Hotels lists (2026-12-26): heading to the next classified heading
    # (House Movers, Household Goods, Ice Cream, House Furnishing Goods)
    ('crockerlangleysa1913sanfrich', 1913, 'hotels', 581311, 581631),
    ('crockerlangleysa1914sanfrich', 1914, 'hotels', 662740, 663369),
    ('crockerlangleysa1916sanfrich', 1916, 'hotels', 658445, 660884),
    ('crockerlangleysa1917sanf',     1917, 'hotels', 647936, 650203),
    ('crockerlangleysa1918sanfrich', 1918, 'hotels', 615158, 617206),
    ('crockerlangleysa1923rlporich', 1923, 'hotels', 644075, 646115),
    ('crockerlangleysa0000vari_s0a0', 1925, 'hotels', 839846, 841608),
    ('polkscrockerlang1930dire', 1930, 'hotels', 841824, 842727),
    ('polkscrockerlang1931dire', 1931, 'hotels', 792549, 793246),
    ('polkscrockerlang1932dire', 1932, 'hotels', 798300, 798933),
    ('polkscrockerlang1933dire', 1933, 'hotels', 697095, 697953),
    ('polkscrockerlang1938dire', 1938, 'hotels', 948965, 949750),
    ('polkscrockerlang1939dire', 1939, 'hotels', 829971, 830637),
    ('polkscrockerlang1940dire', 1940, 'hotels', 845999, 846604),
]
LABEL = {
    1913: 'Crocker-Langley San Francisco Directory, 1913',
    1914: 'Crocker-Langley San Francisco Directory, 1914',
    1916: 'Crocker-Langley San Francisco Directory, 1916',
    1917: 'Crocker-Langley San Francisco Directory, 1917',
    1918: 'Crocker-Langley San Francisco Directory, 1918',
    1923: 'Crocker-Langley San Francisco City Directory, 1923',
    1925: 'Crocker-Langley San Francisco City Directory, 1925',
}
ERAS = {
    '1913-1914': (1913, 1914),
    '1916-1918': (1916, 1917, 1918),
    '1923-1925': (1923, 1925),
    '1930-1933': (1930, 1931, 1932, 1933),
    '1938-1940': (1938, 1939, 1940),
}

SUFFIX = {'av': 'avenue', 'ave': 'avenue', 'avenue': 'avenue', 'st': 'street', 'street': 'street',
          'blvd': 'boulevard', 'boul': 'boulevard', 'ter': 'terrace', 'terr': 'terrace', 'pl': 'place',
          'place': 'place', 'way': 'way', 'dr': 'drive', 'drive': 'drive', 'ct': 'court', 'aly': 'alley',
          'al': 'alley', 'lane': 'lane', 'ln': 'lane', 'park': 'park', 'pk': 'park', 'rd': 'road'}
ABBREV = {'calif': 'california', 'cal': 'california', 'washn': 'washington', 'wash': 'washington',
          'sacto': 'sacramento', 'sac': 'sacramento', 'mont': 'montgomery', 'montg': 'montgomery',
          'leavnwth': 'leavenworth', 'leav': 'leavenworth', 'leavenwth': 'leavenworth',
          'mcalister': 'mcallister', 'ofarrell': 'ofarrell', 'gldn': 'golden', 'vn': 'van'}
ORD = {'1st': '1st', '2d': '2nd', '2nd': '2nd', '3d': '3rd', '3rd': '3rd'}
SKIP_WORDS = re.compile(r'\b(see|contd|continued|tel|phone|r\d|room|bldg|office|mgr|prop)\b', re.I)

ENTRY = re.compile(r"^(?P<name>[A-Z][A-Za-z'&.\- ]{1,40}?)[ ,.]+(?:Apartments?|Apts|Hotel Apartments|Apartment Hotel)?[ ,.]*(?:The[ ,]+)?"
                   r"(?P<num>\d{1,5})(?:[- ]\d{1,5})?[ ,.]+(?P<street>[A-Z0-9][A-Za-z0-9'. ]{1,30}?)\s*$")


def norm_name(n):
    # case-blind: 1939-40 print 'HOTEL MARK HOPKINS' in capitals, and a case-sensitive strip
    # left 'hotel' in the key, so the page's 'Mark Hopkins' never matched it
    n = re.sub(r'\b(Apartments?|Apts|The|Hotel)\b', ' ', n, flags=re.I)
    n = re.sub(r'[^A-Za-z& ]', '', n)
    return ' '.join(n.split()).lower()


def norm_street(s):
    toks = re.sub(r"[.']", '', s).lower().split()
    if not toks:
        return None, None
    suffix = None
    while toks and toks[-1] in SUFFIX:
        suffix = SUFFIX[toks.pop()]
    if not toks:
        return None, None
    toks = [ABBREV.get(t, t) for t in toks]
    base = '-'.join(ORD.get(t, t) for t in toks)
    return base, suffix


def parse():
    out = []
    for item, year, section, a, b in ITEMS:
        path = os.path.join(CORPUS, item + '.txt')
        with open(path, errors='replace') as fh:
            lines = fh.read().split('\n')[a - 1:b - 1]
        n = 0
        for i, raw in enumerate(lines, start=a):
            t = ' '.join(raw.split())
            if not t or SKIP_WORDS.search(t):
                continue
            m = ENTRY.match(t)
            if not m:
                continue
            name = m.group('name').strip(' ,.')
            base, suffix = norm_street(m.group('street'))
            if not base or len(norm_name(name)) < 3:
                continue
            out.append({'item': item, 'year': year, 'section': section, 'line': i, 'raw': t,
                        'name': name, 'name_key': norm_name(name), 'num': int(m.group('num')),
                        'base': base, 'suffix': suffix})
            n += 1
        print(f'{item} {year}: {b - a} lines, {n} entries', file=sys.stderr)
    return out


def page_index():
    idx = collections.defaultdict(list)
    for nb in os.listdir(os.path.join(ROOT, 'san-francisco')):
        nbp = os.path.join(ROOT, 'san-francisco', nb)
        if not os.path.isdir(nbp):
            continue
        for st in os.listdir(nbp):
            stp = os.path.join(nbp, st)
            if not os.path.isdir(stp):
                continue
            parts = st.split('-')
            suffix = parts[-1] if parts[-1] in set(SUFFIX.values()) else None
            base = '-'.join(parts[:-1]) if suffix else st
            for num in os.listdir(stp):
                if num.isdigit() and os.path.exists(os.path.join(stp, num, 'data.json')):
                    idx[(base, int(num))].append((suffix, f'/san-francisco/{nb}/{st}/{num}/'))
    return idx


def pick(idx, base, num, suffix):
    cands = idx.get((base, num), [])
    if re.match(r'^\d', base):  # numbered: avenue only when printed as one
        want = 'avenue' if suffix == 'avenue' else 'street'
        cands = [c for c in cands if c[0] == want]
    elif suffix:
        exact = [c for c in cands if c[0] == suffix]
        cands = exact or [c for c in cands if c[0] in ('street', None)]
    else:
        st = [c for c in cands if c[0] in ('street', None)]
        cands = st or cands
    return cands[0][1] if len(cands) == 1 else None


def match(entries, era, scratch, section='apartments'):
    years = ERAS[era]
    es = [e for e in entries if e['year'] in years and e['section'] == section]
    groups = collections.defaultdict(dict)
    for e in es:
        groups[(e['name_key'], e['num'], e['base'])].setdefault(e['year'], e)
    # addresses carrying two different agreeing names in one year are dropped
    agree = {k: v for k, v in groups.items() if len(v) >= 2}
    byaddr = collections.defaultdict(set)
    for (nk, num, base), v in agree.items():
        byaddr[(num, base)].add(nk)
    idx = page_index()
    out, stats = [], collections.Counter()
    for (nk, num, base), v in sorted(agree.items()):
        stats['agree'] += 1
        if len(byaddr[(num, base)]) > 1:
            stats['two names'] += 1
            continue
        first = v[min(v)]
        path = pick(idx, base, num, first['suffix'])
        if not path:
            stats['no page'] += 1
            continue
        d = json.load(open(os.path.join(ROOT, path.strip('/'), 'data.json')))
        yb = (d.get('parcel') or {}).get('year_built')
        if not yb or yb > min(years) - 1:
            stats['roll year after list or none'] += 1
            continue
        blob = json.dumps(d, ensure_ascii=False).lower()
        # letters only, one space between words: 'St. Thomas' and 'St Thomas' both read 'st thomas'
        flat = ' '.join(re.sub(r"[^a-z& ]", ' ', blob.replace("'", '').replace('\u2019', '')).split())
        if re.search(r'\b' + re.escape(nk) + r'\b', flat):
            stats['name already on page'] += 1
            continue
        stats['candidate'] += 1
        out.append({'name': first['name'], 'name_key': nk, 'num': num, 'base': base, 'path': path,
                    'apn': d.get('apn'), 'year_built': yb, 'years': sorted(v),
                    'raw': {str(y): v[y]['raw'] for y in sorted(v)},
                    'lines': {str(y): [v[y]['item'], v[y]['line']] for y in sorted(v)},
                    'section': first['section']})
    print(era, dict(stats), file=sys.stderr)
    return out


def page_names(path):
    """Names the page already gives the building ('called the X'), for the variant check."""
    d = json.load(open(os.path.join(ROOT, path.strip('/'), 'data.json')))
    names = set()
    for h in d.get('historical_record', []):
        for m in re.finditer(r"called (?:the )?([A-Z][\w'\u2019.\- ]+?)(?:[;,.]| Apartments| Hotel|$)", h.get('description', '')):
            names.add(m.group(1).strip())
    return names


def merge(files):
    """Merge the eras' candidates by page and name, and score each against the page's names."""
    import difflib
    key = lambda s: re.sub(r'[^a-z]', '', s.lower().replace('sainte', 'st').replace('saint', 'st'))
    m = {}
    for f in files:
        for c in json.load(open(f)):
            k = (c['path'], c['name_key'])
            if k not in m:
                m[k] = dict(c, allyears=list(c['years']), allraw=dict(c['raw']), alllines=dict(c['lines']))
            else:
                x = m[k]; x['allyears'] += c['years']; x['allraw'].update(c['raw']); x['alllines'].update(c['lines'])
    out = list(m.values())
    for x in out:
        pn = page_names(x['path'])
        x['page_names'] = sorted(pn)
        x['best'] = max([(difflib.SequenceMatcher(None, key(x['name']), key(n)).ratio(), n) for n in pn] or [(0, '')])
    return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('cmd', choices=['parse', 'match', 'merge'])
    ap.add_argument('files', nargs='*')
    ap.add_argument('--entries', default='entries.jsonl')
    ap.add_argument('--era')
    ap.add_argument('--out')
    ap.add_argument('--section', default='apartments', choices=['apartments', 'hotels'])
    a = ap.parse_args()
    if a.cmd == 'parse':
        with open(a.entries, 'w') as fh:
            for e in parse():
                fh.write(json.dumps(e) + '\n')
    elif a.cmd == 'merge':
        json.dump(merge(a.files), open(a.out, 'w'), indent=1)
    else:
        entries = [json.loads(l) for l in open(a.entries)]
        res = match(entries, a.era, None, a.section)
        json.dump(res, open(a.out, 'w'), indent=1)
