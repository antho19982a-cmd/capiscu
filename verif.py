import re,json,sys,os
sys.path.insert(0,'/tmp/te')
from pop import *
f=sys.argv[1];HIS={};exec(open(f).read())
S={q[0]:v for v,q in L.items()};print(len(HIS),set(S)^set(HIS))
P=json.load(open('/home/claude/rech/res/histoire/merimee-corse.json'))+json.load(open('/home/claude/rech/res/histoire/palissy-corse.json'));norm=lambda s:(s or '').replace("'","’").replace('Evisa','Évisa').replace('L’Ile-','L’Île-')
for s,h in HIS.items():
    if s not in S:continue
    v=S[s];q=dict(zip(Y,C[v]['pop']));pl={**old(v),**q};txt=' '.join(a+' '+' '.join(p) for a,p in h['t'])
    for n,y in re.findall(r'(\d[\d ]*\d|\d+) (?:habitants |personnes )?(?:en|au) (\d{4})',txt):
        n=n.replace(' ','')
        if int(y) in pl and str(pl[int(y)])!=n:print('CHIFFRE',s,n,y,pl.get(int(y)))
    now=str(q[2025]);
    if now not in txt.replace(' ',''):print('PAS DE 2025',s,now)
    for r,y in re.findall(r'(\d+) fois (?:et demie )?(?:plus|moins) d’habitants qu’en (\d{4})',txt):
        a,b=pl[int(y)],q[2025];x=max(a,b)/min(a,b)
        if abs(x-int(r))>.45:print('RATIO',s,r,y,round(x,2))
        if x<int(r) and 'rès de '+r not in txt and abs(x-int(r))>.03:print('PRES DE',s,r,round(x,2))
    mm={y for x in P if v in norm(x.get('Commune_forme_editoriale')).split(';') for y in re.findall(r'\d{4}',x.get('Date_et_typologie_de_la_protection') or '')}
    for a,b in h['m']:
        for y in re.findall(r'(?:lassée?s?|nscrite?s?|rotégés?)(?: dès| en)+ (\d{4})(?: et (?:en )?(\d{4}))?',b):
            for z in y:
                if z and z not in mm:print('PROTECTION',s,a,z,sorted(mm))
    if re.search(r'[:;—]',txt):print('PONCT',s)
    d=dat('h',L[v][1],L[v][2])[0]
    if ' ' not in h['j'] and int(h['j'])!=int(d[8:]):print('DATE',s,h['j'],d)
    if (dat('a',L[v][1],L[v][2])[0][:4]=='1948')!=(h['an']=='1948'):print('AN',s)
