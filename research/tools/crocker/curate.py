#!/usr/bin/env python3
"""Hand-read decisions for the 1913-1940 apartment lists, and the writer.

    python3 research/tools/crocker/curate.py <merged.json> <batch> <pr> [--write]
    python3 research/tools/crocker/curate.py <merged.json> <batch> <pr> --section hotels [--write]

<merged.json> is apartments.py's candidates for every era merged by page and
name (the run's scratch file). Each candidate is published, declined as a
variant of a name the page already carries, or rejected with the reason below.
Without --write it prints what it would do; with it, it writes the findings
file and appends the facts to the pages through pagejson.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import pagejson

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
SECTION = 'hotels' if '--section' in sys.argv and sys.argv[sys.argv.index('--section') + 1] == 'hotels' else 'apartments'
TODAY = '2026-12-26' if SECTION == 'hotels' else '2026-12-19'
# entries apartments.py parsed from the 14 lists
EXAMINED = 5958 if SECTION == 'hotels' else 14374

ITEM = {1913: 'crockerlangleysa1913sanfrich', 1914: 'crockerlangleysa1914sanfrich',
        1916: 'crockerlangleysa1916sanfrich', 1917: 'crockerlangleysa1917sanf',
        1918: 'crockerlangleysa1918sanfrich', 1923: 'crockerlangleysa1923rlporich',
        1925: 'crockerlangleysa0000vari_s0a0', 1930: 'polkscrockerlang1930dire',
        1931: 'polkscrockerlang1931dire', 1932: 'polkscrockerlang1932dire',
        1933: 'polkscrockerlang1933dire', 1938: 'polkscrockerlang1938dire',
        1939: 'polkscrockerlang1939dire', 1940: 'polkscrockerlang1940dire'}


def label(y):
    if y >= 1930:
        return f"Polk's Crocker-Langley San Francisco City Directory, {y}"
    if y >= 1920:
        return f"Crocker-Langley San Francisco City Directory, {y}"
    return f"Crocker-Langley San Francisco Directory, {y}"


def locator(y):
    if SECTION == 'hotels':
        return 'classified section, Hotels'
    return 'classified section, Apartment Buildings' if y >= 1930 else 'classified section, Apartment Houses'


# OCR fixes: the misreading is plain, and the fixed name is the building's
FIX = {'Alvlna': 'Alvina', 'Terba Buena': 'Yerba Buena', 'ZInkand': 'Zinkand',
       'Lafavette': 'Lafayette', 'Northclifle': 'Northcliffe', 'Tremalne': 'Tremaine',
       'Carlwav': 'Carlway', 'Del Rev': 'Del Rey', 'Luxboroueh': 'Luxborough',
       'Plnehurst': 'Pinehurst',
       # hotels, 2026-12-26: OCR, and a bare name printed with "Hotel" in the other years
       'Hotel Bravton': 'Hotel Brayton', 'Worlds Fair Hotel': "World's Fair Hotel", 'DelGiglio': 'Del Giglio',
       'Bank': 'Hotel Bank', 'Anderson': 'Hotel Anderson', 'Prince': 'Prince Hotel', 'Richelieu': 'Hotel Richelieu'}

# one building, one name, printed two ways in two eras: fold the second into the first
MERGE = {"Cross Ways": "Crossways", "Wilkins": "Wilkens", "Del Rey": "Del Rey",
         "Luxboroueh": "Luxborough", "Plnehurst": "Pinehurst", "Spreen's": "Spreen",
         "Sainte Claire": "St Claire", "Kiteroa": "Te Kiteroa"}

REJECT = {
    'L E C': 'initials, not a building name', 'A D': 'initials, not a building name',
    'J H': 'initials, not a building name', 'Annex': 'a generic word, not a name',
    'Fair': 'a doubtful reading', 'Hacer Roya': 'a doubtful reading',
    'Hotel St Marchia': 'a doubtful reading', 'Steiner': 'a street name on a building that is not on Steiner; doubtful',
    'Millranft': 'a doubtful reading', 'Mlllranft': 'a doubtful reading',
    "Van Nee's": 'a doubtful reading',
    'Parramont': 'printed Parramont in 1913-14 and Perramont in 1916-18; neither spelling can be preferred',
    'Perramont': 'printed Parramont in 1913-14 and Perramont in 1916-18; neither spelling can be preferred',
    'De Mart': 'printed De Mart in 1916-18 and De Hart in 1932-33; neither spelling can be preferred',
    'De Hart': 'printed De Mart in 1916-18 and De Hart in 1932-33; neither spelling can be preferred',
    'Arthur Watkins': "reads as a person's name rather than the building's",
    'Washington Martha': "reads as a person's name rather than the building's",
    'Hudnut-Brownlee': "reads as people's names rather than the building's",
    'Burke-Lewis': "reads as people's names rather than the building's",
    'Ross-Early': "reads as people's names rather than the building's",
}
if SECTION == 'hotels':
    # Perramont at 2162 Market is the same dispute as in the apartment lists, so it stays out here too
    REJECT['Perramont'] = 'printed Parramont in the 1913-14 apartment lists and Perramont in 1916-18 and in the 1930-33 hotel lists; the apartment run left the name off for that reason'
KIND = 'a hotel' if SECTION == 'hotels' else 'an apartment house'
NO_THE = re.compile(r"^(El|La|Le|Los|Casa|Chateau|De|Del|Te|Lady|L')\b")


def styled(n):
    n = re.sub(r'\bSt ', 'St. ', n)
    return n if NO_THE.match(n) else 'the ' + n


def main():
    merged, batch, pr = sys.argv[1], sys.argv[2], sys.argv[3]
    write = '--write' in sys.argv
    L = json.load(open(merged))
    # fold the printings of one name on one page into one entry
    groups = {}
    for x in L:
        x['name_fixed'] = MERGE.get(x['name'], FIX.get(x['name'], x['name']))
        groups.setdefault((x['path'], x['name_fixed']), []).append(x)
    for g in groups.values():
        g.sort(key=lambda x: (x['name'] != x['name_fixed'], x['allyears'][0]))
        t = g[0]
        for x in g[1:]:
            t['allyears'] = sorted(set(t['allyears']) | set(x['allyears']))
            t['allraw'].update(x['allraw']); t['alllines'].update(x['alllines'])
            t.setdefault('folded', []).append(x['name'])
            x['folded_into'] = t['name_fixed']
    for x in L:  # a condominium building's page has a block and unit lots, no apn: cite its first lot
        if not x['apn']:
            d = json.load(open(os.path.join(ROOT, x['path'].strip('/'), 'data.json')))
            x['apn'] = d['block'] + d['condominium']['lots'][0]
    findings, n = [], 0
    pages = {}
    for x in L:
        if x.get('folded_into'):
            continue
        n += 1
        ys = sorted(set(int(y) for y in x['allyears']))
        y0, y1 = ys[0], ys[-1]
        name = x['name_fixed']
        printed = [x['name']] + x.get('folded', [])
        if x['best'][0] >= 0.75:
            res = {'status': 'resolved', 'apn': x['apn'], 'path': x['path'], 'by_hand': True, 'checked_on': TODAY,
                   'method': 'Exact number and street on the page; the name reads the same in two directories of the years.'}
            pub = {'status': 'declined', 'note': f"The page already carries the name as {x['best'][1]}; this is the same name, spelled or read another way."}
        elif x['name'] in REJECT:
            res = {'status': 'rejected', 'checked_on': TODAY, 'note': REJECT[x['name']].capitalize() + '.'}
            pub = None
        else:
            res = {'status': 'resolved', 'apn': x['apn'], 'path': x['path'], 'by_hand': False, 'checked_on': TODAY,
                   'method': (f"Name, number and street read the same in {len(ys)} directories ({', '.join(map(str, ys))}) "
                              f"and match the page's address exactly; the roll dates the building {x['year_built']}, "
                              "and the page did not yet carry the name." + (f" OCR read the name as {x['name']}." if x['name'] != name else ''))}
            pub = {'status': 'published', 'pr': str(pr)}
        desc = (f"In {y0} the building was {KIND} called {styled(name)}; it still carried the name in {y1}."
                if y1 != y0 else f"In {y0} the building was {KIND} called {styled(name)}.")
        f = {'id': f'{batch}-{n:04d}', 'date': str(y0), 'date_precision': 'year', 'kind': 'occupancy',
             'address_as_written': f"{x['num']} {x['path'].split('/')[3]}", 'description': desc,
             'extra': {'items': [ITEM[y] for y in ys], 'years': ys, 'section': SECTION,
                       'name_as_printed': printed, 'lines': x['alllines'], 'year_built': x['year_built'],
                       'also_printed': {k: v for k, v in x['allraw'].items() if k != str(y0)}},
             'citation': {'label': label(y0), 'url': f'https://archive.org/details/{ITEM[y0]}',
                          'corpus_path': f'research/corpora/crocker-langley-directories/{ITEM[y0]}.txt',
                          'locator': locator(y0)},
             'raw': {'text': x['allraw'][str(y0)]},
             'confidence': 'high' if x['name'] == name else 'medium', 'resolution': res}
        if pub:
            f['publish'] = pub
        findings.append(f)
        if pub and pub['status'] == 'published':
            pages.setdefault(x['path'], []).append((f, y0, y1))
    pubs = sum(1 for f in findings if f.get('publish', {}).get('status') == 'published')
    print(f'{len(findings)} findings, {pubs} to publish on {len(pages)} pages', file=sys.stderr)
    for f in findings:
        print(f['resolution']['status'], f.get('publish', {}).get('status', '-'), f['resolution'].get('path', ''), '|', f['description'])
    if not write:
        return findings
    for path, fs in pages.items():
        p = os.path.join(ROOT, path.strip('/'), 'data.json')
        d, fmt = pagejson.load(p)
        ids = {s['id'] for s in d.get('sources', [])}
        for f, y0, y1 in fs:
            for y in sorted({y0, y1}):
                sid = f'crocker-langley-{y}'
                if sid not in ids:
                    d.setdefault('sources', []).append({
                        'id': sid, 'name': label(y),
                        'label': f'{label(y)}, classified section, San Francisco Public Library (Internet Archive)',
                        'query': f'https://archive.org/details/{ITEM[y]}', 'retrieved': TODAY})
                    ids.add(sid)
            d.setdefault('historical_record', []).append(
                {'date': str(y0), 'kind': 'occupancy', 'description': f['description'], 'source': f'crocker-langley-{y0}'})
        pagejson.save(p, d, fmt)
    return findings


if __name__ == '__main__':
    fs = main()
    if '--write' in sys.argv and SECTION == 'hotels':
        batch = sys.argv[2]
        out = {'source_id': 'crocker-langley-directories', 'batch': batch, 'read_on': TODAY,
               'notes': ('The classified Hotels lists of the Crocker-Langley and Polk\'s Crocker-Langley directories for '
                         '1913, 1914, 1916, 1917, 1918, 1923, 1925, 1930-1933 and 1938-1940, read in the same five eras as '
                         'the apartment lists. Kept only names whose name, number and street read the same in at least two '
                         'directories of an era, on pages the roll dates before the era began, that the page did not already '
                         'carry; the candidates were read by hand. Parsed by research/tools/crocker/apartments.py '
                         '(--section hotels), decided by research/tools/crocker/curate.py --section hotels.'),
               'coverage': {'unit': 'list entries', 'examined': EXAMINED, 'mentions': len(fs),
                            'remaining': ('Hotels lists of 1919-1922, 1924, 1927-1928, 1934, 1936 and 1942-1944; the '
                                          'about 1,170 agreeing hotel names at numbers with no page; entries the OCR '
                                          'garbled in every year of an era.'),
                            'note': 'Scripts research/tools/crocker/apartments.py and curate.py.'},
               'findings': fs}
        p = os.path.join(ROOT, 'research/findings/crocker-langley-directories', batch + '.json')
        json.dump(out, open(p, 'w'), indent=1, ensure_ascii=False)
        open(p, 'a').write('\n')
    elif '--write' in sys.argv:
        batch = sys.argv[2]
        out = {'source_id': 'crocker-langley-directories', 'batch': batch, 'read_on': TODAY,
               'notes': ('The classified Apartment Houses (from 1930 Apartment Buildings) lists of the Crocker-Langley '
                         'and Polk\'s Crocker-Langley directories for 1913, 1914, 1916, 1917, 1918, 1923, 1925, 1930-1933 '
                         'and 1938-1940, read in five eras. Kept only names whose name, number and street read the same in '
                         'at least two directories of an era, on pages the roll dates before the era began, that the page '
                         'did not already carry; the candidates were read by hand. Parsed by research/tools/crocker/apartments.py, '
                         'decided by research/tools/crocker/curate.py.'),
               'coverage': {'unit': 'list entries', 'examined': EXAMINED, 'mentions': len(fs),
                            'remaining': ('The Hotels lists of these years; 1919-1922, 1924, 1927-1928, 1934, 1936 and 1942-1944 '
                                          'apartment lists; entries the OCR garbled in every year of an era.'),
                            'note': 'Scripts research/tools/crocker/apartments.py and curate.py.'},
               'findings': fs}
        p = os.path.join(ROOT, 'research/findings/crocker-langley-directories', batch + '.json')
        json.dump(out, open(p, 'w'), indent=1, ensure_ascii=False)
        open(p, 'a').write('\n')
