# Comptes des communes de Corse (OFGL, d'après la DGFiP) et taux de taxe foncière (DGFiP)
import json,gzip,urllib.request,urllib.parse
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'capiscu.fr'}),timeout=300) as r:return r.read()
def essai(nom,u):
    try:
        b=get(u);d=json.loads(b);open(f'res/{nom}.json.gz','wb').write(gzip.compress(json.dumps(d,ensure_ascii=False).encode()));print(nom,len(d) if isinstance(d,list) else list(d)[:5],len(b));return d
    except Exception as e:print(nom,'raté',e,getattr(e,'read',lambda:b'')()[:300])
q=urllib.parse.quote
O='https://data.ofgl.fr/api/explore/v2.1/catalog/datasets/'
try:
    c=json.loads(get(O.rstrip('/')+'?limit=100&select=dataset_id'));print([x['dataset_id'] for x in c['results'] if 'commune' in x['dataset_id']])
except Exception as e:print(e)
essai('ofgl-champs',O+'ofgl-base-communes-consolidee')
for d in('2A','2B'):
    essai('finances-'+d,O+'ofgl-base-communes-consolidee/exports/json?select='+q('exer,com_code,com_name,agregat,montant,ptot')+'&where='+q(f'dep_code="{d}"'))
essai('taxe-champs','https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/fiscalite-locale-des-particuliers')
for d in('2A','2B','20'):
    essai('taxe-'+d,'https://data.economie.gouv.fr/api/explore/v2.1/catalog/datasets/fiscalite-locale-des-particuliers/exports/json?where='+q(f'dep="{d}"'))
