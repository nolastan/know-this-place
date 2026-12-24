import json,re,sys
SP=__import__('os').environ.get('WORK','.')  # working dir: readers/r*/rows.jsonl, matched.json, placed.json
d=json.load(open(SP+'/matched.json'))
DEPT={'Education':['school'],'Fire':['fire'],'Police':['police'],'Library':['librar'],'Health':['hospital','gov','office'],'Municipal Ry.':['industrial','gov'],'Public Works':['gov'],'Water':['gov','office']}
res=[]
for i,o in enumerate(d):
    if not o['dates_built']: continue
    pick=None
    for c in o['cands']:
        score,a,p,la,pc,am=c
        namehit = score-(2 if am else 0)
        cls = any(k in (pc or '').lower() for k in DEPT.get(o['department'],[]))
        if am and (namehit>=1 or cls): pick=c; break
    o['i']=i; o['pick']=pick; res.append(o)
json.dump(res,open(SP+'/placed.json','w'),indent=1)
print('dated',len(res),'placed',sum(1 for o in res if o['pick']))
for o in res:
    if not o['pick'] and o['cands']: print('UNPLACED w/cands',o['i'],o['description'][:40],o['land_area'],[ (c[2][15:],c[3],c[4]) for c in o['cands'][:2]])
