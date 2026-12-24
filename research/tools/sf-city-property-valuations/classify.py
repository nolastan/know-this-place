import json,re,sys
SP=__import__('os').environ.get('WORK','.')  # working dir: readers/r*/rows.jsonl, matched.json, placed.json
F=json.load(open(SP+'/valuation-1941.json'))
BUILD=re.compile(r'built|complet|construct|erect|contract|dedicat|opened|accepted|cornerstone|corner stone|put up|addition|wing|reconstruct|rebuilt|earthquake|strengthen|seismic|rehabilit',re.I)
out=open(SP+'/review.txt','w'); c={}
for f in F['findings']:
    r=f['resolution']
    if r['status']!='resolved': continue
    d=json.load(open(r['path'].strip('/')+'/data.json'))
    yrs=[]
    for e in d.get('historical_record') or []:
        m=re.match(r'(\d{4})',str(e.get('date','')))
        t=(e.get('description') or '')+' '+(e.get('kind') or '')
        if m and BUILD.search(t): yrs.append((int(m.group(1)),t[:140]))
    y=int(f['date'])
    dup=[e for e in yrs if (e[0] in (1933,1934,1935,1936) and re.search('reconstr|repair|earthquake|strength|rehab',e[1],re.I))] if f['kind']=='alteration' else [e for e in yrs if abs(e[0]-y)<=1]
    near=[e for e in yrs if 2<=abs(e[0]-y)<=4] if f['kind']!='alteration' else []
    f['_tag']='DUP' if dup else ('NEAR' if near else 'NEW'); f['_dup']=dup[:1]
    c[f['_tag']]=c.get(f['_tag'],0)+1
    print(f['_tag'],f['id'][-4:],r['path'][15:],'|',f['description'],file=out)
    for e in (dup or near)[:3]: print('      ',e,file=out)
json.dump(F,open(SP+'/valuation-1941.json','w'),indent=1,ensure_ascii=False)
print(c)
