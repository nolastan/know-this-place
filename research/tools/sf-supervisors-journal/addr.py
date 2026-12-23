"""Parse a street address as the Journal prints it into EAS fields."""
import re
ORD={'first':1,'second':2,'third':3,'fourth':4,'fifth':5,'sixth':6,'seventh':7,'eighth':8,'ninth':9,'tenth':10,
 'eleventh':11,'twelfth':12,'thirteenth':13,'fourteenth':14,'fifteenth':15,'sixteenth':16,'seventeenth':17,
 'eighteenth':18,'nineteenth':19,'twentieth':20,'thirtieth':30,'fortieth':40}
TENS={'twenty':20,'thirty':30,'forty':40}
TYPES={'street':'ST','st':'ST','avenue':'AVE','ave':'AVE','boulevard':'BLVD','blvd':'BLVD','way':'WAY','drive':'DR',
 'place':'PL','terrace':'TER','court':'CT','lane':'LN','alley':'ALY','road':'RD','plaza':'PLZ','square':'SQ','center':'CTR'}
def suffix(n):
    return 'TH' if 10<=n%100<=20 else {1:'ST',2:'ND',3:'RD'}.get(n%10,'TH')
def ordname(w):
    w=w.lower().replace(' ','-')
    if w in ORD: n=ORD[w]
    elif '-' in w and w.split('-')[0] in TENS and w.split('-')[1] in ORD: n=TENS[w.split('-')[0]]+ORD[w.split('-')[1]]
    else:
        m=re.fullmatch(r'(\d+)(st|nd|rd|th)',w)
        if not m: return None
        n=int(m.group(1))
    return '%02d%s'%(n,suffix(n))
rx=re.compile(r'^(\d{1,5})(?:\s*-\s*(\d{1,5}))?\s*([A-Z]?)\s+(.+?)\s+(Street|St\.?|Avenue|Ave\.?|Boulevard|Blvd\.?|Way|Drive|Place|Terrace|Court|Lane|Alley|Road|Plaza|Square|Center)$',re.I)
def parse(s):
    s=re.sub(r'\s+',' ',s.strip().rstrip('.,'))
    m=rx.match(s)
    if not m: return None
    lo,hi,unit,name,typ=m.groups()
    name=name.strip()
    o=ordname(name)
    nm=o if o else name.upper().replace('.','')
    if nm.startswith('SO ') : nm='SOUTH '+nm[3:]
    rng=None
    if hi:
        h=hi
        if len(hi)<len(lo): h=lo[:len(lo)-len(hi)]+hi
        if int(h)>int(lo): rng='%s-%s'%(lo,h)
    return dict(street_number=lo,street_name=nm,street_type=TYPES[typ.lower().rstrip('.')],range=rng)
