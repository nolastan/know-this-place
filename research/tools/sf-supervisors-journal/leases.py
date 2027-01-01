"""The city's leases of buildings, 1967-1997, from the deduplicated measure titles (measures.py output).
Drafts one row per building and tenant: the earliest adopted new lease, else the earliest adopted
extension, renewal or amendment. The reader then curates the drafts (curate.py)."""
import json,re,sys,collections
from addr import parse
d=json.load(open(sys.argv[1]))
TY=r'(?:Street|Avenue|Boulevard|Way|Drive|Place|Terrace|Court|Lane|Alley|Road|Plaza|Square|Center|St\.|Ave\.)'
A=r'(\d{1,5}(?:\s*-\s*\d{1,5})?\s+(?:[A-Za-z\'.\-]+\s){1,3}?'+TY+')'
rx=re.compile(r'(new lease|lease renewal|renewal of (?:the )?(?:existing )?lease|extension of (?:the )?(?:existing |certain existing )?leases?|amendment (?:and extension )?(?:of|to) (?:the )?(?:existing )?leases?|sublease|leases?|license|rental of space|rental agreement)\b.{0,90}?\bat\s+(?:Fox Plaza,\s+)?'+A+r'(.*)',re.I)
FIX=[(r'Of\S{0,2}ce','Office'),(r'Pu\S{0,2}lic','Public'),(r'\bhy\b','by'),(r'\bIjy\b','by'),(r'Ment\S?d\b','Mental'),(r'Helchy','Hetchy'),(r'WorKs','Works'),(r'MarKet','Market'),
     (r'Mortheast','Northeast'),(r'IMental','Mental'),(r'Cotle Flnforcemenl','Code Enforcement'),(r'Progra\*','Program'),(r'Muncipal','Municipal'),(r'Dant\S*','Department'),(r'iProgram','Program'),
     (r'De\S? partment','Department'),(r'Re- Entry','Re-Entry'),(r'Bayview- Hunters','Bayview-Hunters'),(r'Puhlic','Public'),(r'\.\^rt','Art'),(r'\\\\ ater','Water'),(r'ImprovennenS','Improvement'),(r'Keamy','Kearny'),(r'IVlarket','Market'),(r'OaKdale','Oakdale'),(r'PolK','Polk')]
def clean(s):
    s=re.sub(r'(?:-?\d{1,4}-?\s+)?(?:MONDAY|TUESDAY|WEDNESDAY|THURSDAY|FRIDAY|Monday|Tuesday|Wednesday|Thursday|Friday)[.,]?\s+[A-Za-z]+\.?\s+\d{1,2}\s?,\s+19\d\d(?:\s+\d{1,4}\b)?',' ',s)
    for a,b in FIX: s=re.sub(a,b,s)
    return re.sub(r'\s+',' ',s).strip(' ,;:.')
rows=[]
for r in d:
    if r['k']!='lease' or not r['adopted'] or not r['date']: continue
    full=r['title']+' '+r['after']
    full=re.split(r'\bFile\b|\(Real Estate|\(Supervisor|\bAdopted\b|Resolution No\.|Ordinance No\.|Passed for|\(Finance',full)[0]
    full=clean(full)
    m=rx.search(full)
    if not m: continue
    a=parse(re.sub(r'\s*-\s*','-',m.group(2)))
    if not a: continue
    rest=m.group(3)
    purpose=re.search(r'\bfor\s+(?:the\s+)?(?:use\s+(?:of|by|as)\s+(?:the\s+)?|offices\s+(?:of|for)\s+(?:the\s+)?)?(.{3,200}?)(?:;|\(|$|, retroactive|, at rental| at a rental| at an? (?:monthly|annual))',rest)
    act=m.group(1).lower()
    act='renewal' if 'renew' in act else 'extension' if 'exten' in act else 'amendment' if 'amend' in act else 'sublease' if 'sublease' in act else 'lease'
    pub=re.search(r'(San Francisco Unified School District|Redevelopment Agency|Housing Authority|Hastings College(?: of the Law)?|California Hall Association|Saint Francis Memorial Hospital|Glide Foundation|Mission Neighborhood Center|Potrero Hill Neighborhood House|St\. Boniface Neighborhood Center|General Services Administration|State of California)',full)
    p=clean(purpose.group(1)) if purpose else ''
    p=re.sub(r'^(?:use|offices?|office space)\s+(?:by|for|of)\s+(?:the\s+)?','',p)
    rows.append(dict(n=r['n'],item=r['item'],date=r['date'],measure=r['measure'],file=r['file'],act=act,addr=re.sub(r'\s+',' ',m.group(2)),a=a,purpose=p,public_lessor=pub.group(1) if pub else None,full=full[:400]))
def tkey(p):
    p=p.lower()
    for k in ['public health','social services','community development','employment and training','criminal justice','city demonstration','family support','senior escort','citizens. safety','escort','status of women','human rights','aging','delinquency','retirement','public utilities','hetch hetchy','controller','city attorney','district attorney','city planning','public administrator','civil service','superior court','municipal court','sheriff','police','library','art commission','public works','rent stabilization','parking','record','emergency services','economic development','juvenile','recreation','clean water','ethics','mayor']:
        if re.search(k,p): return k
    return p[:25]
by=collections.OrderedDict()
for r in sorted(rows,key=lambda r:(r['act']!='lease' and r['act']!='sublease',r['date'])):
    k=(r['a']['street_number'],r['a']['street_name'],tkey(r['purpose']))
    by.setdefault(k,r)
out=sorted(by.values(),key=lambda r:(r['a']['street_name'],int(r['a']['street_number']),r['date']))
json.dump(out,open(sys.argv[2],'w'),indent=1)
print(len(rows),'adopted lease rows',len(out),'building-tenant drafts')
