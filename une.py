import urllib.request,urllib.parse,json,os,io,time,math
from PIL import Image
UA={'User-Agent':'capiscu.fr/1.0 (https://capiscu.fr/)'};O='res/cdg/';os.makedirs(O,exist_ok=True)
def get(u):
    for k in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=90).read()
        except Exception as e: er=e;time.sleep(3)
    print(u[:150],er)
g=json.loads(get('https://data.geopf.fr/geocodage/search?'+urllib.parse.urlencode(dict(q='2 avenue de Paris 20000 Ajaccio',limit=3))))
f=g['features'][0];lo,la=f['geometry']['coordinates'];print(f['properties'].get('label'),la,lo)
V={}
for a in range(-7,7):
    for c in range(-7,7):
        x0,y0=lo+a*.00012,la+c*.0001
        r=get(f'https://api.panoramax.xyz/api/search?bbox={x0},{y0},{x0+.00012},{y0+.0001}&limit=200')
        for q in json.loads(r).get('features',[]) if r else []:
            p=q['properties']
            if (p.get('pers:interior_orientation') or {}).get('field_of_view')!=360: continue
            x,y=q['geometry']['coordinates'][:2];dx,dy=(x-lo)*82800,(y-la)*110540
            V[q['id']]=dict(id=q['id'],dx=round(dx),dy=round(dy),m=round(math.hypot(dx,dy),1),dt=p['datetime'],az=p.get('view:azimuth'),vers=round((math.degrees(math.atan2(-dx,-dy))+360)%360),hd=q['assets']['hd']['href'],lic=p.get('license'),prod=[z.get('name') for z in q.get('providers',[])])
L=sorted(V.values(),key=lambda z:z['m']);json.dump(dict(adr=[f['properties'].get('label'),la,lo],l=L),open(O+'pano.json','w'))
pris=[]
for z in L:
    if z['m']<12 or any(math.hypot(z['dx']-q['dx'],z['dy']-q['dy'])<11 for q in pris) or len(pris)>=14: continue
    b=get(z['hd'])
    if b: Image.open(io.BytesIO(b)).convert('RGB').save(O+z['id'][:8]+'.jpg',quality=88);pris.append(z)
open(O+'ok','w').write(str(len(pris)))
