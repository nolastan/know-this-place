"""Scan the Journal of Proceedings OCR (1967-1997) for measure titles carrying a street number.
Usage: python3 scan.py out.json   (then maps.py, or measures.py -> leases.py -> curate.py)
Corpus: research/corpora/sf-supervisors-journal/<item>.txt, each item's _djvu.txt from archive.org, and
items.json from advancedsearch (collection:sanfranciscopubliclibrary AND title:(journal of proceedings)).
Each candidate: item, meeting date (from the running head), title paragraph, the block that follows it
up to the next measure title (file number, measure number, vote)."""
import re,sys,json,glob,os,collections
C=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','corpora','sf-supervisors-journal','')
MON='JANUARY|FEBRUARY|MARCH|APRIL|MAY|JUNE|JULY|AUGUST|SEPTEMBER|OCTOBER|NOVEMBER|DECEMBER'
H=r'(MONDAY|TUESDAY|WEDNESDAY|THURSDAY|FRIDAY|SATURDAY|SUNDAY),?\s+('+MON+r')\s+(\d{1,2}),?\s+(19\d\d)'
headline=re.compile(r'^\s*(?:\(?\d{1,4}\)?\s+)?'+H+r'(?:\s+\(?\d{1,4}\)?)?\s*$',re.I)
STREETS=r'(Street|St\.|Avenue|Ave\.|Boulevard|Blvd\.|Way|Drive|Place|Terrace|Court|Lane|Alley|Road|Plaza|Square|Center)'
addr=re.compile(r'\b(\d{1,5}(?:-\d{1,5})?)\s+((?:[A-Z][a-zA-Z\'.]+\s){1,3})'+STREETS)
MN={m:i+1 for i,m in enumerate(MON.split('|'))}
SKIP={'journalofproceed93sanfrich'}   # 1998: the Legistar batches cover it
out=[]
for f in sorted(glob.glob(C+'journal*.txt')):
    item=os.path.basename(f)[:-4]
    if item in SKIP: continue
    t=open(f,errors='replace').read()
    t=re.sub(r'([a-z])-[ \t]*\n\s*([a-z])',r'\1\2',t)   # dehyphenate words only
    yrs=collections.Counter(m.group(4) for l in t.split('\n') for m in [headline.match(l)] if m)
    good={y for y,n in yrs.items() if n>=15}
    paras=re.split(r'\n\s*\n',t)
    cur=None
    for i,p in enumerate(paras):
        for l in p.split('\n'):
            m=headline.match(l)
            if m and m.group(4) in good:
                cur='%s-%02d-%02d'%(m.group(4),MN[m.group(2).upper()],int(m.group(3)))
        q=re.sub(r'\s+',' ',p).strip()
        if not re.match(r'^\[?(Resolution|Ordinance|Motion|Resolutions)\b',q,re.I): continue
        if len(q)>900: continue
        a=addr.findall(q)
        if not a: continue
        blk=[]
        for x in paras[i+1:i+8]:
            xx=re.sub(r'\s+',' ',x).strip()
            if re.match(r'^\[?(Resolution|Ordinance|Motion)\b',xx,re.I): break
            blk.append(xx)
        out.append(dict(item=item,date=cur,title=q,next=' '.join(blk)[:700],addrs=[x[0]+' '+x[1]+x[2] for x in a]))
json.dump(out,open(sys.argv[1],'w'),indent=0)
print(len(out),sum(1 for x in out if not x['date']),'undated')
