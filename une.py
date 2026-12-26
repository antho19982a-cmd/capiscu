import urllib.request,json,os,io,time,math
from PIL import Image
UA={'User-Agent':'capiscu.fr'};la,lo=41.9170165,8.7370837;V={}
def get(u):
    for k in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=90).read()
        except Exception as e: er=e;time.sleep(3)
    print(u[:150],er)
# bandes à l'ouest et au sud
for a in range(-9,3):
    for c in range(-5,3):
        x0,y0=lo+a*.00012,la+c*.00010
        r=get(f'https://api.panoramax.xyz/api/search?bbox={x0},{y0},{x0+.00012},{y0+.0001}&limit=300')
        for f in json.loads(r).get('features',[]) if r else []:
            p=f['properties']
            if (p.get('pers:interior_orientation') or {}).get('field_of_view')!=360: continue
            x,y=f['geometry']['coordinates'][:2];dx,dy=(x-lo)*82800,(y-la)*110540
            V[f['id']]=dict(id=f['id'],dx=round(dx),dy=round(dy),m=round(math.hypot(dx,dy),1),dt=p['datetime'],az=p.get('view:azimuth'),vers=round((math.degrees(math.atan2(-dx,-dy))+360)%360),hd=f['assets']['hd']['href'],lic=p.get('license'),prod=[q.get('name') for q in f.get('providers',[])])
L=sorted(V.values(),key=lambda z:z['m']);json.dump(L,open('res/lamparo/pano2.json','w'));os.makedirs('res/lamparo/p360',exist_ok=True)
n=0
for z in L:
    if z['m']<16 or z['m']>62 or z['dy']>4 or z['dx']>6 or os.path.exists('res/lamparo/p360/'+z['id'][:8]+'.jpg') or n>16: continue
    b=get(z['hd'])
    if b: Image.open(io.BytesIO(b)).convert('RGB').save('res/lamparo/p360/'+z['id'][:8]+'.jpg',quality=90);n+=1
open('res/lamparo/fini2.txt','w').write(str(n))
