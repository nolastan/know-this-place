"""Group scan.py's candidates into kinds and collapse duplicate titles (a measure prints when introduced,
when passed for printing and when adopted). Keeps leases, purchases, sales and 'other' measures; zoning,
landmarks and condominium maps were taken elsewhere. Marks a title adopted when its block shows a vote or a
numbered measure. Usage: python3 measures.py cand.json measures.json"""
import json,re,sys,collections
d=json.load(open(sys.argv[1]))
def k(t):
    t=t.lower()
    if re.search(r'map of|final map|tentative map|parcel map|subdivision',t): return 'map'
    if re.search(r'zoning|reclassif|use classification|conditional use|planning commission|special use|height and bulk|planned unit|interim control|planning code',t): return 'zoning'
    if 'landmark' in t: return 'landmark'
    if re.search(r'assessment costs|abatement|nuisance|lien|gas and electric services',t): return 'enforce'
    if re.search(r'alcohol|liquor|beverage control|type \d\d',t): return 'liquor'
    if re.search(r'meeting .* (held|convene)|to be held at|hold .*meeting',t): return 'meeting'
    if re.search(r'loading|tow-away|traffic|stop sign|meter|bus zone|curb|sidewalk|encroach|retaining wall|street (vacation|improvement)|vacat|refund|claim|settle|suit|litigation|street light|sewer|revocable permi|driveway|parking (zone|restriction|prohibit)|one-way|speed',t): return 'street'
    if re.search(r'lease|rental|\brent\b|sublease|licen[cs]e agreement|space at',t): return 'lease'
    if re.search(r'purchas|acqui|accept.*(deed|gift|offer)|condemn|eminent domain',t): return 'purchase'
    if re.search(r'\bsale\b|\bsell|surplus|convey|exchange',t): return 'sale'
    if re.search(r'bond|financ|mortgage revenue|revenue bonds',t): return 'finance'
    return 'other'
ADOPT=re.compile(r'(?<!moved )\badopted\b|Finally passed|Motion No\.?\s*M?\d+[- ]\d\d|Resolution No\.?\s*\d+[- ]\d\d|Ordinance No\.?\s*\d+[- ]\d\d',re.I)
g=collections.OrderedDict()
for x in d:
    x['k']=k(x['title'])
    if x['k'] not in ('lease','purchase','sale','other','finance'): continue
    g.setdefault(re.sub(r'[^a-z0-9]','',x['title'].lower())[:150],[]).append(x)
rows=[]
for v in g.values():
    ad=[x for x in v if ADOPT.search(x['next']) and not re.search(r'Resolution No\.?\s*$|Resolution No\.\s+(Adopted|Referred|Passed)',x['next'][:80])]
    best=sorted(ad,key=lambda x:x['date'] or '9')[0] if ad else None
    x=best or v[0]
    num=re.search(r'(Resolution|Motion|Ordinance) No\.?\s*(M?\d+)[- ](\d\d)\b',x['next'])
    fil=re.search(r'File(?: No\.)?\s*(\d+-\d+-\d+(?:\.\d+)?)',x['next'])
    rows.append(dict(n=len(rows)+1,k=x['k'],item=x['item'],date=x['date'],adopted=bool(best),measure=('%s No. %s-%s'%num.groups()) if num else None,file=fil.group(1) if fil else None,title=x['title'],after=x['next'][:250]))
json.dump(rows,open(sys.argv[2],'w'),indent=0)
print(sum(len(v) for v in g.values()),'titles',len(rows),'after duplicates',sum(r['adopted'] for r in rows),'adopted')
