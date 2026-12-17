"""Coast Review sweep: every sentence naming a downtown building that stood before 1906.

Run from a scratch directory, never from inside the corpus:
    python3 -I research/tools/coast_review/join.py research/corpora/coast-review joined
    python3 -I research/tools/coast_review/sweep.py      # writes hits2.json (repeated ads dropped)
    python3 -I research/tools/coast_review/ctx.py 600 <n> ...   # wider context + issue headers for hit n
                                                                 # (reads hits3.json: hits2 less ad lines)
Issue dates come from the 'MONTH, YYYY' cover headers and, for 1894-95, 'Vol. NN. Month, YYYY';
a hit whose next header is not the following month is dated to the year only.
See research/sources/coast-review.md.
"""
import re,glob,os,json,collections
M='JANUARY|FEBRUARY|MARCH|APRIL|MAY|JUNE|JULY|AUGUST|SEPTEMBER|OCTOBER|NOVEMBER|DECEMBER'
hdr=re.compile(r'(?:\b('+M+r')[,.]?\s+(1[8S][7-9S]\d|190[0-6])\b|Vol[^A-Za-z]{0,6}\d{2}[.,]?\s+([A-Z][a-z]{2,8})[,.]?\s+(1[8S][7-9S]\d|190\d)\b)')
MN=['january','february','march','april','may','june','july','august','september','october','november','december']
def mon(x):
    x=x.lower().replace('k','r')
    for n in MN:
        if x[:3]==n[:3]: return n.title()
    return None
B=re.compile(r"(Mills\s+(?:B(?:uilding|ldg|lock)|building)|Merchants'?\s+Exchange|Kohl\s+B|Kohl\s+\(|Hayward\s+B|Rialto\s+B|Rialto\s+office|Crossley|Chronicle\s+[Bb](?:uilding|ldg)|Spreckels\s+B|Call\s+[Bb]uilding|Mutual\s+Savings|Flood\s+[Bb]uilding|Atlas\s+B|Shreve\s+B|Monadnock\s+(?:B|b)uilding|Ferry\s+[Bb]uilding|Union\s+Depot)")
out=[]
for f in sorted(glob.glob('joined/*.txt')):
    t=open(f).read(); item=os.path.basename(f)[:-4]
    hh=[]
    for m in hdr.finditer(t):
        mo=m.group(1) or m.group(3); y=(m.group(2) or m.group(4)).replace('S','8')
        mo=mon(mo)
        if mo: hh.append((m.start(),mo,int(y)))
    mode=collections.Counter(h[2] for h in hh).most_common(1)[0][0]
    lo,hi=mode-1,mode
    heads=[h for h in hh if lo<=h[2]<=hi+1]
    for m in B.finditer(t):
        s=t.rfind('. ',max(0,m.start()-400),m.start()); s=s+2 if s>=0 else m.start()-300
        e=t.find('. ',m.end(),m.end()+400); e=e+1 if e>0 else m.end()+300
        d=[h for h in heads if h[0]<m.start()]
        d=f"{d[-1][1]} {d[-1][2]}" if d else f'?{lo}'
        out.append({'item':item,'pos':m.start(),'date':d,'b':m.group(1),'s':t[s:e]})
cnt=collections.Counter(re.sub(r'[^a-z]','',o['s'].lower())[:120] for o in out)
res=[];seen=set()
for o in out:
    k=re.sub(r'[^a-z]','',o['s'].lower())[:120]
    if cnt[k]>2 or k in seen: continue   # ads repeat
    seen.add(k); res.append(o)
json.dump(res,open('hits2.json','w'),indent=0)
print(len(out),len(res)); print(collections.Counter(o['b'].split()[0] for o in res))
