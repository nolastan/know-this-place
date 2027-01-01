"""Condominium map approvals in the Journal, 1975-1997 -> findings.
Input: the scan's candidates (scan.py out.json). Output: findings JSON.
One finding per address: the earliest meeting at which the map's approval was adopted."""
import json,re,sys,collections
from addr import parse
cand,out=sys.argv[1],sys.argv[2]
d=json.load(open(cand))
TY=r'(?:Street|Avenue|Boulevard|Way|Drive|Place|Terrace|Court|Lane|Alley|Road|Plaza|Square|St\.|Ave\.)'
rx=re.compile(r'(?:approving|approve)\s+(?:the\s+)?(?:final\s+)?map\s+of\s+(\d[\d\- ]{0,12}[A-Z]?\s+(?:[A-Za-z\'.\-]+\s){1,4}?'+TY+r')(?:,?\s+(?:also\s+)?known\s+as\s+([^,;]{2,60}?))?,\s+(?:being\s+)?(?:a|an)\s+([^.;:,(]{0,90}?condominium[^.;:,(]*)',re.I)
ADOPT=re.compile(r'(?<!moved )\badopted\b|Finally passed|Motion No\.?\s*M?\d+[- ]\d\d|Resolution No\.?\s*\d+[- ]\d\d',re.I)
MON='January|February|March|April|May|June|July|August|September|October|November|December'
rows=[]
for x in d:
    if not x['date']: continue
    full=x['title']+' '+x['next']
    m=rx.search(full)
    if not m or re.search(r'disapprov|tentative|parcel map|rescind',x['title'],re.I): continue
    blk=x['next']
    if not ADOPT.search(blk): continue
    num=re.search(r'(Resolution|Motion) No\.?\s*(M?\d+)[- ](\d\d)\b',blk)
    fil=re.search(r'File(?: No\.)?\s*(\d+)-(\d+)-(\d+(?:\.\d+)?)',blk)
    a=parse(m.group(1))
    if not a: continue
    y=int(x['date'][:4])
    fy=int(fil.group(2)) if fil else None
    ok=fy is None or (y%100 in (fy,(fy+1)%100))
    rows.append(dict(x=x,m=m,a=a,num=num,fil=fil,ok=ok))
by=collections.OrderedDict()
for r in sorted(rows,key=lambda r:(not r['ok'],r['x']['date'])):
    k=(r['a']['street_number'],r['a']['street_name'],r['a']['street_type'])
    if k in by: continue
    by[k]=r
F=[];bad=[]
for i,(k,r) in enumerate(by.items(),1):
    x,m,a=r['x'],r['m'],r['a']
    typ=re.sub(r'\s+',' ',m.group(3)).strip().lower()
    typ=re.sub(r'\s*\.$','',typ)
    typ=re.split(r'\s*being\b|\s*and adopting',typ)[0].strip()
    typ=re.sub(r'live\W?[a-z]?\W?ork','live/work',typ)
    typ=re.sub(r'condominium\s+\S.*$',lambda q:'condominium subdivision' if re.search(r'sub|div|vis|bd',q.group(0)) else q.group(0),typ)
    typ=typ.replace('sub-division','subdivision')
    bl=re.search(r"Lots?\s+(\d{1,3}[A-Z]?),?\s+in\s+Assessor'?s\s+Block\s+(?:No\.?\s*)?(\d{3,4}[A-Z]?)",x['title']+' '+x['next'])
    aka=(m.group(2) or '').strip()
    if aka and (len(aka)>40 or re.search(r'[^A-Za-z0-9 \'&.\-]',aka)): aka=''
    meas=None
    if r['num']: meas='%s No. %s-%s'%(r['num'].group(1),r['num'].group(2),r['num'].group(3))
    fil='-'.join(r['fil'].groups()) if r['fil'] else None
    dt=x['date']; y,mo,dd=dt.split('-')
    longd='%s %d, %s'%(MON.split('|')[int(mo)-1],int(dd),y)
    what=('the building known as %s'%aka) if aka else 'the property'
    desc='The Board of Supervisors approved the map making %s a %s'%(what,typ)
    desc+=' (%s).'%meas if meas else '.'
    lab='Journal of Proceedings, Board of Supervisors of the City and County of San Francisco, %s'%longd
    if fil: lab+=', File %s'%fil
    if meas: lab+=', %s'%meas
    f=dict(id='board-condo-maps-1975-1997-%04d'%i,date=dt,date_precision='day',kind='planning decision',
        address_as_written=re.sub(r'\s+',' ',m.group(1)),street_number=a['street_number'],street_name=a['street_name'],street_type=a['street_type'],
        description=desc,
        extra=dict(meeting=dt,item=x['item'],record_date=y,**({'file':fil} if fil else {}),**({'measure':meas} if meas else {}),**({'address_range_as_recorded':a['range']} if a['range'] else {}),condominium_type=typ,**({'assessor_block_as_recorded':bl.group(2).zfill(4),'assessor_lot_as_recorded':bl.group(1).zfill(3) if bl.group(1)[-1].isdigit() else bl.group(1).zfill(4)} if bl else {})),
        citation=dict(label=lab,url='https://archive.org/details/'+x['item'],corpus_path='research/corpora/sf-supervisors-journal/%s.txt'%x['item'],locator='meeting of %s'%longd+(', File %s'%fil if fil else '')),
        raw=dict(text=re.sub(r'\s+',' ',(x['title']+' '+x['next'])[:260])),
        confidence='high' if r['ok'] else 'medium',
        resolution=dict(status='unresolved'))
    if not r['ok']: f['raw']['note']='The running head\'s year and the file number\'s year disagree; check the date.'
    F.append(f)
doc=dict(source_id='sf-supervisors-journal',batch='board-condo-maps-1975-1997',read_on='2026-12-23',
  notes='Board of Supervisors approvals of condominium maps at one street address, 1975-1997 (volumes 70-92), from the Journal of Proceedings OCR on the Internet Archive. Until about 1983 the Board approved the map by resolution or motion ("Resolution approving map of 637 Powell Street, a condominium"); from then on by "Motion approving final map of ..., a condominium subdivision/project". One finding per address: the earliest meeting whose record shows the measure adopted; disapprovals, tentative and parcel maps are left out. The fact is when the property became condominiums. Scripts: research/tools/sf-supervisors-journal/ (scan.py, addr.py, maps.py).',
  coverage=dict(unit='volumes',examined=66,mentions=len(rows),remaining='Tentative-map appeals, parcel maps and condominium-conversion appeals were not extracted; maps whose title the OCR split before the street name were missed.'),findings=F)
json.dump(doc,open(out,'w'),indent=1,ensure_ascii=False)
print(len(rows),'adopted rows',len(F),'findings',sum(1 for f in F if f['confidence']=='medium'),'date doubtful')
