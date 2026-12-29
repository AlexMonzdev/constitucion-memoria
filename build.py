"""Uso: python3 build.py a.json  (a.json: texto literal del BOE por artículo). Genera index.html desde plantilla.html"""
import json,re,sys,os
D=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[D,D+'/../tema01']
from datos import *
from notes import N
d=json.load(open(sys.argv[1]))
W=re.compile(r'[^\W_]+')
STOP=set("a al ante bajo con de del desde el en entre e la las lo los no ni o u para por que se sin sino sobre su sus un una y es son como".split())
out=[]
for n in range(1,66):
    ps=[x for c,x in d['A'][str(n)] if c in('parrafo','parrafo_2')]
    toks=[(i,m.start(),m.end()) for i,p in enumerate(ps) for m in W.finditer(p)]
    key=[set() for _ in ps]
    for ph in M[n][0].split('|'):
        for i,p in enumerate(ps):
            k=p.lower().find(ph.lower())
            if k>=0:
                pre=re.match(r'^(\d+\.|[a-j]\)) ',p); off=len(pre[0]) if pre else 0
                for j,m in enumerate(W.finditer(p[off:])):
                    if m.start()+off>=k and m.end()+off<=k+len(ph) and m[0].lower() not in STOP: key[i].add(j)
                break
        else: sys.exit(f'art {n}: no está «{ph}»')
    P=[]
    for i,p in enumerate(ps):
        m=re.match(r'^(\d+\.|[a-j]\)) (.*)$',p)
        P.append([m[1] if m else '',m[2] if m else p,sorted(key[i])])
    P=[[a,b,c] for a,b,c in P]
    note,w=N[n]
    out.append(dict(n=n,t=TIT.get(n,d['T'][str(n)].rstrip('.')),p=P,e=note,w=[re.sub('^⚠️ ','',x) for x in w]+EXTRA.get(n,[]),r=M[n][1],f=[x for x in M[n][2].split('|') if x]))
js=json.dumps(out,ensure_ascii=False,separators=(',',':')).replace('},{"n"','},\n{"n"').replace('<','\\u003c')
t=open(D+'/plantilla.html',encoding='utf8').read().replace('/*ARTS*/[]',js).replace('/*GRUPOS*/[]',json.dumps(G,ensure_ascii=False))
open(D+'/index.html','w',encoding='utf8').write(t)
print(len(t),[(a['n'],sum(len(p[2]) for p in a['p']),sum(len(W.findall(p[1])) for p in a['p'])) for a in out])
