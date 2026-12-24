# Fabrique communes.json à partir des fichiers de la branche « recherche » (Insee, DVF, OSM, Wikidata)
import duckdb,json,pandas as pd,glob,unicodedata,sys
from shapely.geometry import shape
R='/home/claude/site/'; Z=sys.argv[1]+'/'
q=duckdb.connect(); q.sql(f"create view i as select * from '{Z}insee.parquet' where GEO_OBJECT in ('COM','REG')")
def T(tab,an=None):
    d=q.sql(f"select GEO g,TIME_PERIOD a,TAB_MEASURE m,max(OBS_VALUE) v from i where ID_TAB='{tab}'"+(f" and TIME_PERIOD='{an}'" if an else '')+" group by all").fetchall(); o={}
    for g,a,m,v in d: o.setdefault(g,{})[(a,m)]=v
    return o
MA=json.load(open(R+'src/mairies.json')); COM=json.loads('['+open(R+'communes.js',encoding='utf-8').read().split('COMMUNES=[')[1].rsplit('];',1)[0].strip()+']')
PO={c[0]:c for c in COM}; assert len(PO)==360 and all(m[2] in PO for m in MA)
age,lg,l68,rv,nd,rd=T('POP_T1','2023'),T('LOG_T1','2023'),T('LOG_T1','1968'),T('REV_T1','2023'),T('RFD_G1'),None
eq={}
for t in ('EQUIP_T1','EQUIP_T2','EQUIP_T3'):
    for g,m,l,v in q.sql(f"select GEO,TAB_MEASURE,TAB_MEASURE_LABEL,OBS_VALUE from i where ID_TAB='{t}' and OBS_VALUE>0").fetchall(): eq.setdefault(g,{})[l.split('– ')[-1]]=int(v)
f=lambda s:unicodedata.normalize('NFD',s).encode('ascii','ignore').decode().lower().replace('-',' ').replace("'",' ').replace('  ',' ').strip() if s else ''
osm={t['ref:INSEE']:t.get('name:co') for t in json.load(open(Z+'osm.json'))}; wd={}
for x in json.load(open(Z+'wikidata.json')): wd[x['code']['value']]=x.get('co',{}).get('value')
# ventes : une seule maison ou un seul appartement par vente, hors neuf sur plan, prix hors frais
d=pd.concat([pd.read_csv(p,dtype={'code_commune':str},usecols=['id_mutation','date_mutation','nature_mutation','valeur_fonciere','code_commune','type_local','surface_reelle_bati','id_parcelle'],low_memory=False) for p in sorted(glob.glob(Z+'dvf-*.gz'))])
v=d[d.nature_mutation=='Vente']; auto=set(v[v.type_local.isin(['Local industriel. commercial ou assimilé'])].id_mutation); L=v[v.type_local.isin(['Maison','Appartement'])]
n=L.groupby('id_mutation').agg(nb=('type_local','size'),t=('type_local','first'),s=('surface_reelle_bati','sum'),p=('valeur_fonciere','first'),c=('code_commune','first'),an=('date_mutation','first'))
n['an']=n.an.str[:4]; u=n[(n.nb==1)&(n.s>=9)&~n.index.isin(auto)].copy(); u['m2']=u.p/u.s; u=u[u.m2.between(300,20000)]
EP=json.load(open(R+'attente/dechets/epci.json',encoding='utf-8')); ep={c:e for e in EP for c in e[2]}
MT={"Sud Corse":29.4,"Alta Rocca":22.7,"Calvi Balagne":22.6,"Pieve de l’Ornano et du Taravo":20.4,"Sartenais Valinco Taravo":19.1,"L’Île-Rousse Balagne":18.3,"Nebbiu Conca d’Oru":17.7,"Costa Verde":13.6,"Spelunca Liamone":12.3,"Cap Corse":12.2,"Celavu Prunelli":9,"Oriente":8.7,"Pays Ajaccien":7.6,"Centre Corse":7.3,"Fium’Orbu Castellu":7.2,"Marana Golo":6,"Pasquale Paoli":5.2,"Castagniccia Casinca":4.4,"Bastia":4.3}
G={x['properties']['code']:shape(x['geometry']).buffer(0) for x in json.load(open('/home/claude/villages/communes.geojson'))['features']}
nomEP=lambda n:next(k for k in ep if f(k.replace('’',"'"))==f(n.replace('’',"'")))
def stat(x):
    o={}
    for t,k in (('Maison','m'),('Appartement','a')):
        w=x[x.t==t]
        if len(w)>=10: o[k]=[round(w.m2.median()),round(w.p.median()/1000)*1000,len(w)]
    return o
K={g:round for g in ()}; out=[]; SL={m[0]:(m[2],m[3]) for m in MA}; CE={m[0]:ep[nomEP(m[2])][0] for m in MA}
A=lambda g,k:age[g].get(('2023',k),0) or 0
def fiche(g,nom,slug):
    a={'j':A(g,'POP_AGE_Y_LT15')+A(g,'POP_AGE_Y15T24'),'m':A(g,'POP_AGE_Y25T39')+A(g,'POP_AGE_Y40T54')+A(g,'POP_AGE_Y55T64'),'v':A(g,'POP_AGE_Y65T79')+A(g,'POP_AGE_Y_GE80')}
    l=lg[g]; L_=[round(l.get(('2023',k),0) or 0) for k in ('DWELLINGS_OCS_DW_MAIN','DWELLINGS_OCS_DW_SEC_DW_OCC','DWELLINGS_OCS_DW_VAC')]
    b=[round(sum(x for (y,m),x in nd.get(g,{}).items() if m==k and x and '2016'<=y<='2025')) for k in ('LVB','DTH')]
    return dict(n=nom,s=slug,c=g,age=[round(a[k]) for k in 'jmv'],log=L_,l68=round(l68[g].get(('1968','DWELLINGS_OCS_DW_SEC_DW_OCC'),0) or 0),nd=b,rev=rv.get(g,{}).get(('2023','MED_SL')),pv=rv.get(g,{}).get(('2023','PR_MD60')),eq=eq.get(g,{}))
for m in MA:
    g=m[0]; x=fiche(g,m[2],m[3]); p=PO[m[2]]; x.update(pop=p[1],km=p[4],pt=p[3],d=p[2],dv=stat(u[u.c==g]),ep=CE[g],om=ep[nomEP(m[2])][1],mt=MT[CE[g]],nbv=int((u.c==g).sum()))
    w,o=wd.get(g),osm.get(g); x['co']='' if not w or f(w)==f(m[2].replace('’',"'")) or (o and f(o)!=f(w)) else (o or w).replace("' ","’").replace("'","’")
    x['v']=sorted((SL[h] for h,s in G.items() if h!=g and s.distance(G[g])<.0004),key=lambda z:-PO[z[0]][1][-1]); out.append(x)
EPS={e[0]:dict(dv=stat(u[u.c.isin([m[0] for m in MA if CE[m[0]]==e[0]])])) for e in EP}
co=fiche('94','Corse',''); co['dv']=stat(u)
an={t:{y:[round(w.p.median()),round(w.m2.median()),len(w)] for y,w in u[u.t==t].groupby('an')} for t in ('Maison','Appartement')}
json.dump(dict(c=out,ep=EPS,co=co,an=an),open(R+'attente/communes/communes.json','w'),ensure_ascii=False,separators=(',',':'))
# contrôles
s=lambda k:[sum(x[k][i] for x in out) for i in range(len(out[0][k]))]
print('communes',len(out),'noms corses',sum(1 for x in out if x['co'])); print('ages',s('age'),co['age']); print('logements',s('log'),co['log']); print('naissances/deces',s('nd'),co['nd']); print('revenu connu',sum(1 for x in out if x['rev']),co['rev'],co['pv'])
print('prix maison',sum('m' in x['dv'] for x in out),'appart',sum('a' in x['dv'] for x in out),'corse',co['dv']); print(an); print('voisins',min(len(x['v']) for x in out),max(len(x['v']) for x in out),[x['n'] for x in out if not x['v']]); print({k for x in out for k in x['eq']})
for n_ in ('Levie','Ajaccio','Ota','Zonza','Bonifacio'): x=next(x for x in out if x['n']==n_); print({k:v for k,v in x.items() if k!='d'})
