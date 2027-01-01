"""Publish a Journal findings file onto existing pages (route A), and hold the rest.
Usage: python3 publish.py <findings.json> <pr> [--hold-unpaged "<why>"]
- resolved, page on disk, publish unset  -> historical_record entry + source, publish=published
- resolved, no page, publish unset       -> held: unresolved, extra.placed_apn, note (only with --hold-unpaged)
Run from the repository root. Pages are written through research/tools/pagejson.py."""
import json,os,sys
sys.path.insert(0,'research/tools'); import pagejson
F,PR=sys.argv[1],sys.argv[2]
hold=sys.argv[sys.argv.index('--hold-unpaged')+1] if '--hold-unpaged' in sys.argv else None
MON='January February March April May June July August September October November December'.split()
d=json.load(open(F))
pages=0;pub=0;held=0
for f in d['findings']:
    r=f['resolution']
    if r['status']!='resolved' or f.get('publish',{}).get('status'): continue
    p=r['path'].strip('/')+'/data.json'
    if not os.path.exists(p):
        if hold:
            f.setdefault('extra',{})['placed_apn']=r['apn']
            f['resolution']={'status':'unresolved','by_hand':True,'checked_on':r.get('checked_on'),
                'note':'Placed on parcel %s (%s), held: %s Method: %s'%(r['apn'],r['path'],hold,r.get('method',''))}
            held+=1
        continue
    data,fmt=pagejson.load(p)
    y,m,dd=f['date'].split('-')
    sid='sf-supervisors-journal-'+f['date']
    entry={'date':f['date'],'kind':f['kind'],'description':f['description'],'source':sid}
    hr=data.setdefault('historical_record',[])
    if any(e.get('description')==entry['description'] for e in hr):
        f['publish']={'status':'declined','note':'already on the page'}; continue
    hr.append(entry)
    srcs=data.setdefault('sources',[])
    if not any(s.get('id')==sid for s in srcs):
        srcs.append({'id':sid,'name':'Journal of Proceedings, Board of Supervisors of the City and County of San Francisco, %s %d, %s'%(MON[int(m)-1],int(dd),y),
            'label':'Board of Supervisors Journal of Proceedings, San Francisco Public Library (Internet Archive)',
            'query':f['citation']['url'],'retrieved':'2026-12-23'})
    pagejson.save(p,data,fmt)
    f['publish']={'status':'published','pr':PR}
    pub+=1
json.dump(d,open(F,'w'),indent=2,ensure_ascii=False)
open(F,'a').write('\n')
print('published',pub,'held',held)
