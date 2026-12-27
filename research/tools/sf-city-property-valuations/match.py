"""Join valuation rows to pages: block -> pages on that block, then name words against the page text."""
import json, re, glob, os, sys
SP=__import__('os').environ.get('WORK','.')  # working dir: readers/r*/rows.jsonl, matched.json, placed.json
os.chdir('/home/user/know-this-place')
rows=[]
for r in ['r1','r2','r3','r4']:
    for l in open(f'{SP}/readers/{r}/rows.jsonl'):
        o=json.loads(l)
        if '_leaf' not in o: rows.append(o)
def blk(b):
    m=re.match(r'^(\d+)-?([A-Z]?)',b.strip().upper())
    return m.group(1).zfill(4)+m.group(2) if m else None
pages={}
for f in glob.glob('san-francisco/**/data.json',recursive=True):
    d=json.load(open(f)); a=(d.get('parcel') or {}).get('apn') or d.get('apn')
    if not a: continue
    b=a[:4]+(a[4] if len(a)>4 and a[4].isalpha() else '')
    pages.setdefault(b,[]).append((a,'/'+os.path.dirname(f)+'/',json.dumps(d).lower(),(d.get('parcel') or {}).get('lot_area_sqft'),(d.get('parcel') or {}).get('property_class')))
STOP={'school','high','junior','the','and','co','engine','truck','playground','branch','station','street','of','no','elementary','elem','annex','#'}
out=[]
for o in rows:
    words=[w for w in re.findall(r"[a-z]+",o['description'].lower().split('/')[0]) if w not in STOP and len(w)>2]
    cands=[]
    for b in o['blocks']:
        k=blk(b)
        for a,p,t,la,pc in pages.get(k,[]):
            hit=[w for w in words if w in t]
            try: area=float(o['land_area'].replace(',',''))
            except: area=None
            am= bool(area and la and abs(la-area)/area<0.03)
            cands.append((len(hit)+(2 if am else 0),a,p,la,pc,am))
    cands.sort(reverse=True)
    o['cands']=[c for c in cands if c[0]>0][:4]; o['npages']=len(cands)
    out.append(o)
json.dump(out,open(f'{SP}/matched.json','w'),indent=1)
dated=[o for o in out if o['dates_built']]
print('rows',len(out),'dated',len(dated),'dated with a name hit',sum(1 for o in dated if o['cands']),'dated on a block with pages',sum(1 for o in dated if o['npages']))
