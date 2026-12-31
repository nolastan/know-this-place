"""After a merge conflict on a page, take main's data.json and re-add this pass's published entries.
Usage (repo root): git checkout --theirs <page>/data.json ...; python3 reapply.py <page dir> ...
Idempotent: an entry or source already on the page is not added twice."""
import json,sys
sys.path.insert(0,'research/tools'); import pagejson
MON='January February March April May June July August September October November December'.split()
paths={'/'+p.strip('/')+'/' for p in sys.argv[1:]}
for b in ['board-measures-1967-1997','board-condo-maps-1975-1997']:
    for f in json.load(open('research/findings/sf-supervisors-journal/%s.json'%b))['findings']:
        if f.get('publish',{}).get('status')!='published' or f['resolution']['path'] not in paths: continue
        p=f['resolution']['path'].strip('/')+'/data.json'
        d,fmt=pagejson.load(p)
        sid='sf-supervisors-journal-'+f['date']; y,m,dd=f['date'].split('-')
        hr=d.setdefault('historical_record',[])
        if not any(e.get('description')==f['description'] for e in hr):
            hr.append({'date':f['date'],'kind':f['kind'],'description':f['description'],'source':sid})
        s=d.setdefault('sources',[])
        if not any(x.get('id')==sid for x in s):
            s.append({'id':sid,'name':'Journal of Proceedings, Board of Supervisors of the City and County of San Francisco, %s %d, %s'%(MON[int(m)-1],int(dd),y),
                'label':'Board of Supervisors Journal of Proceedings, San Francisco Public Library (Internet Archive)','query':f['citation']['url'],'retrieved':'2026-12-23'})
        pagejson.save(p,d,fmt); print('reapplied',f['id'],p)
