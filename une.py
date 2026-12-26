import urllib.request,urllib.parse,json,os,math,io,time
from PIL import Image
os.makedirs('res/lamparo',exist_ok=True);UA={'User-Agent':'capiscu.fr (contact via site)'}
def get(u,t=40):
    for k in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t).read()
        except Exception as e: er=e;time.sleep(3)
    print(u[:120],er)
R={}
r=get('https://nominatim.openstreetmap.org/search?format=json&limit=5&q='+urllib.parse.quote('Le Lamparo, Ajaccio'));R['nom']=json.loads(r) if r else None
r=get('https://nominatim.openstreetmap.org/search?format=json&limit=5&q='+urllib.parse.quote('Boulevard Pascal Rossini, Ajaccio'));R['bd']=json.loads(r) if r else None
q='[out:json];nwr(around:2500,41.919,8.733)["name"~"amparo",i];out center;'
r=get('https://overpass-api.de/api/interpreter?data='+urllib.parse.quote(q),60);R['osm']=json.loads(r).get('elements') if r else None
la,lo=41.9185,8.7330
for s in (R['osm'] or []):
    c=s.get('center',s);la,lo=c['lat'],c['lon'];break
else:
    if R['nom']: la,lo=float(R['nom'][0]['lat']),float(R['nom'][0]['lon'])
R['pt']=[la,lo]
def com(p): 
    r=get('https://commons.wikimedia.org/w/api.php?format=json&'+urllib.parse.urlencode(p));return json.loads(r) if r else {}
P={}
for g in (dict(generator='geosearch',ggscoord=f'{la}|{lo}',ggsradius=500,ggslimit=60,ggsnamespace=6),dict(generator='search',gsrsearch='Ajaccio "Pascal Rossini"',gsrnamespace=6,gsrlimit=30),dict(generator='search',gsrsearch='Ajaccio Rossini boulevard nuit',gsrnamespace=6,gsrlimit=20),dict(generator='search',gsrsearch='Ajaccio Lamparo',gsrnamespace=6,gsrlimit=20)):
    P.update(com(dict(action='query',prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=500,**g)).get('query',{}).get('pages',{}))
L=[]
for i,x in P.items():
    if 'imageinfo' not in x: continue
    f=x['imageinfo'][0];m=f['extmetadata'];L.append(dict(t=x['title'],w=f['width'],h=f['height'],u=f['url'],th=f.get('thumburl'),a=m.get('Artist',{}).get('value','')[:150],l=m.get('LicenseShortName',{}).get('value'),d=m.get('DateTimeOriginal',{}).get('value','')[:30]))
R['com']=L
from PIL import ImageDraw
T=[]
for k,x in enumerate(L[:60]):
    if not x['th'] or x['w']<1000: continue
    b=get(x['th'])
    try:i=Image.open(io.BytesIO(b)).convert('RGB');i.thumbnail((300,230));ImageDraw.Draw(i).text((6,6),str(k),fill='red');T.append(i)
    except Exception as e: pass
if T:
    S=Image.new('RGB',(1860,235*(-(-len(T)//6))));[S.paste(i,(k%6*310,k//6*235)) for k,i in enumerate(T)];S.save('res/lamparo/planche.jpg',quality=85)
# vue aerienne IGN
def ign(n,half,w,h):
    kx=111320*math.cos(math.radians(la));ky=110540;hy=half*h/w
    u='https://data.geopf.fr/wms-r/wms?SERVICE=WMS&VERSION=1.3.0&REQUEST=GetMap&LAYERS=HR.ORTHOIMAGERY.ORTHOPHOTOS&STYLES=&FORMAT=image/jpeg&CRS=EPSG:4326&WIDTH=%d&HEIGHT=%d&BBOX=%f,%f,%f,%f'%(w,h,la-hy/ky,lo-half/kx,la+hy/ky,lo+half/kx)
    b=get(u,90); b and open(f'res/lamparo/{n}.jpg','wb').write(b)
ign('ign-large',260,2160,2700);ign('ign-pres',110,2160,2700)
json.dump(R,open('res/lamparo/res.json','w'),ensure_ascii=False)
