import re,json,urllib.request,urllib.parse
def get(u,t=180,h=False):
    with urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'capiscu.fr','Origin':'https://capiscu.fr'}),timeout=t) as f:
        b=f.read();return (b,{k.lower():v for k,v in f.headers.items()}) if h else b
print('CORS',get('https://data.geopf.fr/wmts?SERVICE=WMTS&VERSION=1.0.0&REQUEST=GetTile&LAYER=ORTHOIMAGERY.ORTHOPHOTOS.1950-1965&STYLE=BDORTHOHISTORIQUE&FORMAT=image/png&TILEMATRIXSET=PM&TILEMATRIX=14&TILEROW=6095&TILECOL=8589',60,True)[1])
G='https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST='
w=get(G+'GetCapabilities').decode('utf8','replace');N=re.findall(r'<Name>([^<]*)</Name>',w)
K=[n for n in N if re.search('ortho|graphe|mosa|pva|cliche|date|ocs|artif|foret|FOREST|littoral|landcover|clc|bati|rpg',n,re.I) and not re.search('ADMIN|20(0|1[0-9]|2[0-2])\\b.*RPG',n)];print(K)
F=G+'GetFeature&OUTPUTFORMAT=application/json&SRSNAME=EPSG:4326&COUNT=3&TYPENAMES='
for n in K:
    if re.search('ortho|graphe|mosa|pva|cliche|date',n,re.I):
        try:
            j=json.loads(get(F+n+'&BBOX=41.915,8.73,41.925,8.745,urn:ogc:def:crs:EPSG::4326',60));print('WFS',n,j.get('numberMatched'),[f['properties'] for f in j['features'][:3]])
        except Exception as e:print('WFS',n,str(e)[:80])
for d,b in(('Ajaccio','41.87,8.57,42.0,8.86'),('Corse','41.3,8.5,43.05,9.6')):
    for q in('','&CQL_FILTER='):
        if q:continue
        j=get(G+f'GetFeature&RESULTTYPE=hits&TYPENAMES=BDTOPO_V3:batiment&BBOX={b},urn:ogc:def:crs:EPSG::4326').decode();print('bâtiments',d,re.findall(r'numberMatched="(\d+)"',j))
def dg(q,n=8):
    try:
        for d in json.loads(get(f'https://www.data.gouv.fr/api/1/datasets/?page_size={n}&q='+urllib.parse.quote(q)))['data']:
            print('DG',q[:30],'|',d['title'][:110],'|',(d.get('organization') or {}).get('name'),'|',d['license'],'|',d['last_update'][:10],'|',[(r['title'][:46],r['format'],(r.get('filesize') or 0)//1000,r['url'][:170]) for r in d['resources'][:5]])
    except Exception as e:print('DG',q,e)
for q in("consommation d'espaces naturels agricoles et forestiers","consommation espaces Cerema communes 2009 2024","recensement agricole 2020 communes","Agreste recensement agricole série 1970","CORINE Land Cover statistiques communes","forêts anciennes corse","trait de côte Histolitt","corse occupation sol Collectivité"):dg(q)
try:
    j=json.loads(get('https://data.corsica/data-fair/api/v1/datasets?size=60&select=title,slug,href&q='+urllib.parse.quote('littoral OR agricole OR foncier OR urbanisme OR forêt')));print('CORSICA',j.get('count'),[x['title'] for x in j['results']])
except Exception as e:print('corsica',e)
