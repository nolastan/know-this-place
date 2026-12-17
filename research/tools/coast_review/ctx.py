"""Print context and the nearest issue headers for sweep hits. See sweep.py."""
import json,re,sys
k=json.load(open('hits3.json'))
M='JANUARY|FEBRUARY|MARCH|APRIL|MAY|JUNE|JULY|AUGUST|SEPTEMBER|OCTOBER|NOVEMBER|DECEMBER'
h=re.compile(r'(?:\b('+M+r')[,.]?\s+(1[8S][7-9S]\d|190\d)\b|Vol[^A-Za-z]{0,6}\d{2}[.,]?\s+([A-Z][a-z]{2,8})[,.]?\s+(1[8S][7-9S]\d|190\d)\b)')
W=int(sys.argv[1])
for a in sys.argv[2:]:
    o=k[int(a)]; t=open('joined/'+o['item']+'.txt').read(); p=o['pos']
    before=[m.group(0) for m in h.finditer(t,0,p)][-1:]
    after=[m.group(0) for m in h.finditer(t,p)][:1]
    pg=re.findall(r'(?:Coast|COAST)\s+\S{0,12}\s+(\d{2,4})|(\d{2,4})\s+(?:The\s+)?(?:Coast|COAST)\s+R',t[max(0,p-6000):p])
    print(f'## {a} {o["item"]} {o["date"]} prev={before} next={after} pages={pg[-2:]}')
    print(t[max(0,p-W):p+W//2]); print()
