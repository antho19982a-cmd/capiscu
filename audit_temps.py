# Audit des sources pour « La Corse à travers le temps »
import re,json,math,gzip,os,concurrent.futures as cf,urllib.request,urllib.parse
os.makedirs('res/temps',exist_ok=True)
def get(u,t=120,h=False):
    r=urllib.request.Request(u,headers={'User-Agent':'capiscu.fr','Origin':'https://capiscu.fr'})
    with urllib.request.urlopen(r,timeout=t) as f:
        b=f.read(); return (b,dict(f.headers)) if h else b
W='https://data.geopf.fr/wmts?SERVICE=WMTS&VERSION=1.0.0&REQUEST='
c=get(W+'GetCapabilities').decode('utf8','replace');print('capabilities',len(c))
L=[]
for b in re.findall(r'<Layer>(.*?)</Layer>',c,re.S):
    g=lambda p:(re.search(p,b,re.S) or [None,''])[1]
    i=g(r'<ows:Identifier>([^<]*)');bb=g(r'<ows:LowerCorner>([^<]*)')+' '+g(r'<ows:UpperCorner>([^<]*)')
    z=[int(x) for x in re.findall(r'<TileMatrix>(\d+)',b)]
    L.append(dict(id=i,t=g(r'<ows:Title>([^<]*)'),bb=bb,f=g(r'<Format>([^<]*)'),tms=re.findall(r'<TileMatrixSet>([^<]*)',b),z=[min(z),max(z)] if z else [],st=re.findall(r'<Style[^>]*>.*?<ows:Identifier>([^<]*)',b,re.S)[:2],a=g(r'<ows:Abstract>([^<]*)')[:220]))
json.dump(L,open('res/temps/couches.json','w'),ensure_ascii=False)
K=re.compile('ORTHO|LANDCOVER|OCSGE|ETATMAJOR|SCAN|CASSINI|TERRIER|PLANIGN|CADASTRAL|LIMITES_ADM|TRAIT|LITTO|FOREST|FORET|RPG|ARTIF|PVA|BDCARTO_ETAT|TOPO',re.I)
def tuile(la,lo,z):n=2**z;return int((lo+180)/360*n),int((1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n)
P=[(la/100,lo/100) for la in range(4140,4301,8) for lo in range(860,956,8)]
def dans(b):
    try:x=[float(v) for v in b.split()];return x[0]<9.56 and x[2]>8.53 and x[1]<43.03 and x[3]>41.33
    except:return True
T=[l for l in L if K.search(l['id']) and dans(l['bb']) and 'PM' in l['tms'] or K.search(l['id']) and dans(l['bb']) and any(t.startswith('PM') for t in l['tms'])]
print(len(L),'couches,',len(T),'à tester')
def essai(l,p):
    z=min(13,l['z'][1]);x,y=tuile(*p,z)
    try:
        b,h=get(W+f"GetTile&LAYER={urllib.parse.quote(l['id'])}&STYLE={urllib.parse.quote((l['st'] or ['normal'])[0])}&FORMAT={l['f']}&TILEMATRIXSET={next(t for t in l['tms'] if t.startswith('PM'))}&TILEMATRIX={z}&TILEROW={y}&TILECOL={x}",40,True);return len(b),h.get('Access-Control-Allow-Origin')
    except Exception as e:return -1,str(e)[:40]
O=[]
with cf.ThreadPoolExecutor(12) as ex:
    for l in T:
        # d'abord 6 points, puis la grille complète si l'un répond
        r=list(ex.map(lambda p:essai(l,p),[(41.92,8.74),(42.3,9.15),(42.7,9.45),(41.59,9.28),(42.56,8.76),(42.1,9.5)]))
        if not any(n>1500 for n,_ in r):continue
        g=list(ex.map(lambda p:essai(l,p),P)) if re.search('ORTHOPHOTOS',l['id']) else r
        O.append(dict(id=l['id'],t=l['t'],z=l['z'],f=l['f'],st=l['st'],tms=l['tms'],six=[n for n,_ in r],cors=r[0][1],ok=sum(n>1500 for n,_ in g),n=len(g),g=[n for n,_ in g],a=l['a']))
        print(l['id'],'|',l['t'],'| z',l['z'],l['f'],l['st'][:1],'| 6pts',[n for n,_ in r],'| grille',O[-1]['ok'],'/',len(g),'| cors',r[0][1])
json.dump(O,open('res/temps/corse.json','w'),ensure_ascii=False)
w=get('https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetCapabilities').decode('utf8','replace')
N=re.findall(r'<Name>([^<]*)</Name>',w);print(len(N),'wfs');print([n for n in N if re.search('ortho|graphe|mosa|pva|batiment|ocsge|artif|forest|foret|littoral|lieu|zone_d_hab',n,re.I)][:120])
F='https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature&OUTPUTFORMAT=application/json&SRSNAME=EPSG:4326&TYPENAMES='
try:
    j=json.loads(get(F+'BDTOPO_V3:batiment&COUNT=2&BBOX=41.915,8.73,41.92,8.74,urn:ogc:def:crs:EPSG::4326'));print('bâtiments',j.get('numberMatched'),json.dumps(j['features'][0]['properties'],ensure_ascii=False))
except Exception as e:print('bat',e)
for q in('consommation espaces naturels agricoles forestiers cerema','corine land cover commune','recensement agricole commune surface agricole 1970 2020','trait de cote corse','occupation du sol corse'):
    try:
        for d in json.loads(get('https://www.data.gouv.fr/api/1/datasets/?page_size=6&q='+urllib.parse.quote(q)))['data']:
            print('DG',q[:22],'|',d['title'],'|',(d.get('organization') or {}).get('name'),'|',d['license'],'|',d['last_update'][:10],'|',[(r['title'][:50],r['format'],(r.get('filesize') or 0)//1000,r['url'][:150]) for r in d['resources'][:4]])
    except Exception as e:print(q,e)
