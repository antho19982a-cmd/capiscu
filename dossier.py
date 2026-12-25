import json,re,sys
from collections import defaultdict
S='/home/claude/rech/res/histoire/';norm=lambda s:(s or '').replace("'","’")
L=list(json.load(open(S+''+__import__('os').environ.get('LOT','lot3')+'.json')));C={c['n']:c for c in json.load(open('/home/claude/site/src/communes/communes.json'))['c']}
M=json.load(open(S+'merimee-corse.json'));P=json.load(open(S+'palissy-corse.json'));T=open(S+'tableau.txt').read()
a,b=map(int,sys.argv[1:3])
for v in L[a:b]:
    print('=====',v)
    for x in M:
        if v in [{'Evisa':'Évisa','L’Ile-Rousse':'L’Île-Rousse'}.get(z,z) for z in norm(x.get('Commune_forme_editoriale')).split(';')]:print('#',x['Titre_editorial_de_la_notice'],'|',x.get('Format_abrege_du_siecle_de_construction'),x.get('Datation_de_l_edifice') or '','|',(x.get('Date_et_typologie_de_la_protection') or '').replace(' : ',' '),'|',re.sub(r'\s+',' ',(x.get('Historique') or ''))[:1500])
