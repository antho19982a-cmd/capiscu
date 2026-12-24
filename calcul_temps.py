# Calculs géographiques pour « La Corse à travers le temps » : bâtiments datés, dates des photos, sols
import json,gzip,urllib.request,urllib.parse,struct,math,collections,os,time,csv,io,concurrent.futures as cf
from shapely.geometry import shape,Point,box,mapping
from shapely.ops import transform,unary_union
from shapely.strtree import STRtree
from shapely import make_valid
from pyproj import Transformer
import shapely
def get(u,t=240):
    for n in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'capiscu.fr'}),timeout=t) as f:return f.read()
        except Exception as e:
            if n==5:raise
            time.sleep(4*(n+1))
G='https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature&OUTPUTFORMAT=application/json&SRSNAME=EPSG:4326&'
BB='41.3,8.5,43.05,9.6,urn:ogc:def:crs:EPSG::4326'
D='res/temps/';os.makedirs(D+'bati',exist_ok=True)
L93=Transformer.from_crs(4326,2154,always_xy=True).transform;MER=Transformer.from_crs(4326,3857,always_xy=True).transform
CO=[(f['properties']['code'],make_valid(transform(L93,shape(f['geometry'])))) for f in json.load(open(D+'communes.geojson'))['features']]
TR=STRtree([g for _,g in CO])
def tout(n,cnt=5000,bb=BB,tri=None):
    o=[];i=0
    while 1:
        j=json.loads(get(G+f'TYPENAMES={n}&BBOX={bb}&COUNT={cnt}&STARTINDEX={i}'+(f'&SORTBY={tri}' if tri else '')))
        o+=j['features'];i+=cnt
        if len(j['features'])<cnt:return o
# 1. dates des photos, par zone
ile=unary_union([g for _,g in CO]).buffer(3000).simplify(300)
R={}
for k,n in {'1950':'ORTHOIMAGERY.ORTHOPHOTOS.GRAPHE.1950-1965:graphe_bdortho','1950b':'ORTHOIMAGERY.ORTHOPHOTOS.1950-1965.GRAPHE-MOSAIQUAGE:graphe','1965':'ORTHOIMAGERY.ORTHOPHOTOS.GRAPHE.1965-1980:graphe_bdortho','1980':'ORTHOIMAGERY.ORTHOPHOTOS.GRAPHE.1980-1995:graphe_bdortho','2000':'ORTHOIMAGERY.ORTHOPHOTOS.GRAPHE.2000-2005:graphe_bdortho','2006':'ORTHOIMAGERY.ORTHOPHOTOS.GRAPHE.2006-2010:graphe_bdortho','2011':'ORTHOIMAGERY.ORTHOPHOTOS.GRAPHE.2011-2015:graphe_bdortho','2016':'ORTHOIMAGERY.ORTHOPHOTOS.GRAPHE.2016-2020:graphe_bdortho','2021':'ORTHOIMAGERY.ORTHOPHOTOS.GRAPHE.2021-2023:graphe_bdortho','fin':'ORTHOIMAGERY.ORTHOPHOTOS.GRAPHE-MOSAIQUAGE:graphe_bdortho'}.items():
    try:
        Z=collections.defaultdict(list)
        for f in tout(n):
            p=f['properties'];g=make_valid(transform(L93,shape(f['geometry']))).intersection(ile)
            if g.is_empty:continue
            Z[(str(p.get('date_vol') or p.get('begin_date'))[:10],str(p.get('end_date') or '')[:10],p.get('pva') or p.get('nom'),p.get('echelle'))].append(g)
        O=[]
        for q,v in sorted(Z.items(),key=str):
            u=unary_union(v);O.append([*q,round(u.area/1e6,1),mapping(shapely.set_precision(transform(Transformer.from_crs(2154,4326,always_xy=True).transform,u.simplify(60)),1e-4))])
        R[k]=O;print('dates',k,[x[:5] for x in O][:14],len(O))
    except Exception as e:print('dates',k,'raté',e)
json.dump(R,open(D+'dates.json','w'),separators=(',',':'))
# 2. bâtiments
def carre(b):
    return tout('BDTOPO_V3:batiment',5000,b+',urn:ogc:def:crs:EPSG::4326','cleabs')
Q=[f'{41.3+i*.1:.2f},{8.5+j*.1:.2f},{41.4+i*.1:.2f},{8.6+j*.1:.2f}' for i in range(18) for j in range(11)]
vus=set();T=collections.defaultdict(list);S=collections.defaultdict(lambda:collections.Counter());A=collections.defaultdict(lambda:collections.Counter());U=collections.Counter();app=collections.Counter()
US={'Résidentiel':1,'Commercial et services':2,'Industriel':3,'Agricole':4,'Annexe':5,'Religieux':6,'Sportif':7,'Indifférencié':0}
n17=2**12;C=20037508.342789244;TW=2*C/n17
def traiter(F):
    for f in F:
        p=f['properties'];i=p['cleabs']
        if i in vus:continue
        vus.add(i)
        if p.get('etat_de_l_objet') not in(None,'En service'):continue
        try:g=shapely.force_2d(shape(f['geometry']));l=make_valid(transform(L93,g))
        except Exception:continue
        a=l.area;c=l.representative_point();k=[CO[z][0] for z in TR.query(c,predicate='within')]
        if not k:continue
        y=p.get('date_d_apparition');y=int(y[:4]) if y else 0;y=y if 1000<y<2027 else 0
        U[p.get('usage_1')]+=1;app[(p.get('appariement_fichiers_fonciers') or 'aucun')[:1]]+=1
        S[k[0]][y]+=1;A[k[0]][y]+=a
        if a<12:continue
        m=transform(MER,g.simplify(4e-6));m=max(m.geoms,key=lambda q:q.area) if m.geom_type!='Polygon' else m
        x,yy=m.representative_point().coords[0];tx,ty=int((x+C)/TW),int((C-yy)/TW)
        X0,Y0=tx*TW-C,C-ty*TW;pt=[(round((u-X0)/TW*65535),round((Y0-v)/TW*65535)) for u,v in list(m.exterior.coords)[:-1]][:60]
        if len(pt)<3 or not all(-20000<u<85000 and -20000<v<85000 for u,v in pt):continue
        b=struct.pack('<BBHBhhHH',0 if not y else max(1,y-1799) if y>=1799 else 1,US.get(p.get('usage_1'),0),min(65535,round(a)),len(pt),0,0,min(65535,max(0,pt[0][0])),min(65535,max(0,pt[0][1])))
        q=(min(65535,max(0,pt[0][0])),min(65535,max(0,pt[0][1])))
        for u,v in pt[1:]:b+=struct.pack('<hh',max(-32768,min(32767,u-q[0])),max(-32768,min(32767,v-q[1])));q=(u,v)
        T[(tx,ty)].append((y or 9999,b))
with cf.ThreadPoolExecutor(5) as ex:
    for r in ex.map(carre,Q):traiter(r)
print('bâtiments',len(vus),'gardés',sum(map(len,T.values())),'sans date',sum(s[0] for s in S.values()),'sur',sum(sum(s.values()) for s in S.values()));print(U,app)
print('surface sans date',round(sum(a[0] for a in A.values())/sum(sum(a.values()) for a in A.values()),3))
I={}
for (tx,ty),v in T.items():
    v.sort(key=lambda z:z[0]);b=b''.join(z[1] for z in v);open(D+f'bati/{tx}-{ty}.bin','wb').write(b);I[f'{tx}-{ty}']=[len(v),len(b)]
json.dump(I,open(D+'bati/index.json','w'),separators=(',',':'));print(len(I),'carrés',sum(b for _,b in I.values()),max(I.values()))
json.dump({k:{'n':dict(S[k]),'a':{y:round(v) for y,v in A[k].items()}} for k in S},open(D+'bati_communes.json','w'),separators=(',',':'))
# 3. CORINE Land Cover, surfaces par commune et par grand type
M={}
for an,n in {'1990':'LANDCOVER.CLC90_FR:clc90_fr','2000':'LANDCOVER.CLC0OR_FR:clc00r_fr','2006':'LANDCOVER.CLC06R_FR:clc06r_fr','2012':'LANDCOVER.CLC12R_FR:clc12r_fr','2018':'LANDCOVER.CLC18_FR:clc18_fr'}.items():
    try:
        F=tout(n,1000);print('CLC',an,len(F),F[0]['properties']);n_=0
        for f in F:
            p=f['properties'];code=str(next((v for q,v in p.items() if 'code' in q.lower()),''))
            if len(code)!=3:continue
            g=make_valid(transform(L93,shape(f['geometry'])))
            for z in TR.query(g,predicate='intersects'):
                a=CO[z][1].intersection(g).area
                if a>50:M.setdefault(CO[z][0],{}).setdefault(an,{}).setdefault(code,0);M[CO[z][0]][an][code]+=a
    except Exception as e:print('CLC',an,'raté',e)
json.dump({c:{y:{k:round(v/1e4,1) for k,v in d.items()} for y,d in m.items()} for c,m in M.items()},open(D+'clc.json','w'),separators=(',',':'))
# 4. consommation d'espaces, Cerema, 2011 à 2025
try:
    j=json.loads(get('https://www.data.gouv.fr/api/1/datasets/?page_size=10&q='+urllib.parse.quote("consommation espaces Cerema 1er janvier 2011 au 1er janvier 2025")))
    u=[r['url'] for d in j['data'] for r in d['resources'] if r['url'].endswith('conso-com.csv') and '2025' in d['title']][0];b=get(u,600);print(u,len(b))
    try:t=b.decode('utf8')
    except:t=b.decode('latin1')
    s=';' if t[:3000].count(';')>t[:3000].count(',') else ',';r=csv.DictReader(io.StringIO(t),delimiter=s);print(r.fieldnames)
    k=next(c for c in r.fieldnames if c.lower() in('idcom','insee','codgeo'));X=[x for x in r if x[k][:2] in('2A','2B')];print(len(X),X[0]);json.dump(X,open(D+'cerema.json','w'),ensure_ascii=False)
except Exception as e:print('cerema',e)
