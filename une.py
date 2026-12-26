import urllib.request,json,os,math,io,time
from PIL import Image,ImageDraw
os.makedirs('res/lamparo/pano',exist_ok=True);UA={'User-Agent':'capiscu.fr'}
def get(u,t=60):
    for k in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t).read()
        except Exception as e: er=e;time.sleep(3)
    print(u[:160],er)
la,lo=41.9170165,8.7370837;L={}
for d in (0.0006,0.0012):
    r=get(f'https://api.panoramax.xyz/api/search?bbox={lo-d*1.3},{la-d},{lo+d*1.3},{la+d}&limit=200')
    if r:
        for f in json.loads(r).get('features',[]):
            p=f['properties'];x,y=f['geometry']['coordinates'][:2];m=math.hypot((x-lo)*82800,(y-la)*110540)
            br=(math.degrees(math.atan2((lo-x)*82800,(la-y)*110540))+360)%360
            L[f['id']]=dict(id=f['id'],m=round(m,1),dt=p.get('datetime'),az=p.get('view:azimuth'),vers=round(br),fov=(p.get('pers:interior_orientation') or {}).get('field_of_view'),lic=p.get('license'),prod=[q.get('name') for q in f.get('providers',[])],a={k:v['href'] for k,v in f['assets'].items()})
L=sorted(L.values(),key=lambda z:z['m']);print(len(L));T=[]
json.dump(L,open('res/lamparo/pano.json','w'),ensure_ascii=False)
for k,z in enumerate(L[:48]):
    b=get(z['a'].get('sd') or z['a'].get('thumb'))
    if not b: continue
    i=Image.open(io.BytesIO(b)).convert('RGB');i.thumbnail((620,420));ImageDraw.Draw(i).text((6,6),f"{k} {z['m']}m {z['dt'][:10]} az{z['az']} vers{z['vers']} fov{z['fov']}",fill='red');T.append(i)
if T:
    S=Image.new('RGB',(1890,425*(-(-len(T)//3))));[S.paste(i,(k%3*630,k//3*425)) for k,i in enumerate(T)];S.save('res/lamparo/pano.jpg',quality=80)
open('res/lamparo/pano-fini.txt','w').write(str(len(L)))
