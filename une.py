import urllib.request,urllib.parse,json,os,io,time
from PIL import Image,ImageDraw
os.makedirs('res/oru2',exist_ok=True);UA={'User-Agent':'capiscu.fr (contact via site)'}
def get(u,t=60):
    for k in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t).read()
        except Exception as e: er=e;time.sleep(3)
    print(u[:160],er)
L=[];vu=set()
def info(js):
    for x in js.get('query',{}).get('pages',{}).values():
        if 'imageinfo' not in x or x['title'].split(':')[-1] in vu: continue
        f=x['imageinfo'][0];m=f.get('extmetadata',{})
        if f['width']<1000 or not x['title'].lower().endswith(('jpg','jpeg','png')): continue
        vu.add(x['title'].split(':')[-1]);L.append(dict(t=x['title'],w=f['width'],h=f['height'],u=f['url'],th=f.get('thumburl'),a=m.get('Artist',{}).get('value','')[:200],l=m.get('LicenseShortName',{}).get('value'),d=m.get('DateTimeOriginal',{}).get('value','')[:30],desc=m.get('ImageDescription',{}).get('value','')[:250]))
for lg,T in (('en',["Monte d'Oro","Col de Vizzavona","Monte Rotondo Massif"]),('fr',["Monte d'Oro","Col de Vizzavona","Vizzavona","Vivario","Bocognano","Massif du Monte Rotondo","Forêt de Vizzavona"]),('de',["Monte d'Oro","Vizzavona"]),('it',["Monte d'Oro (Corsica)","Monte d'Oro"]),('co',["Monte d'Oru"])):
    for t in T:
        r=get(f'https://{lg}.wikipedia.org/w/api.php?format=json&action=query&redirects=1&generator=images&gimlimit=100&prop=imageinfo&iiprop=url|size|extmetadata&iiurlwidth=500&titles='+urllib.parse.quote(t))
        if r: info(json.loads(r))
for q in ("Monte d'Oro Corse neige","Monte d'Oro Corsica snow","Monte d'Oro Corsica winter","Vizzavona neige","Vizzavona snow","Monte d'Oru","Monte d'Oro Vizzavona","Bocognano neige","Corse montagne neige hiver","Corsica mountains snow winter","Monte d'Oro ski rando"):
    r=get('https://api.openverse.org/v1/images/?page_size=20&license_type=commercial,modification&q='+urllib.parse.quote(q))
    for x in (json.loads(r).get('results',[]) if r else []):
        if x['id'] in vu or (x.get('width') or 0)<1000: continue
        vu.add(x['id']);L.append(dict(t=(x['title'] or '')+' ['+q+']',w=x['width'],h=x['height'],u=x['url'],th=x['thumbnail'],a=x['creator'],l=x['license']+' '+str(x['license_version']),d='',src=x['foreign_landing_url'],desc=' '.join(z['name'] for z in (x.get('tags') or [])[:12])))
    time.sleep(1)
json.dump(L,open('res/oru2/liste.json','w'),ensure_ascii=False);T=[]
for k,x in enumerate(L[:150]):
    b=get(x['th'] or x['u'],30)
    try:i=Image.open(io.BytesIO(b)).convert('RGB');i.thumbnail((230,170));ImageDraw.Draw(i).text((4,4),str(k),fill='red',font_size=24);T.append(i)
    except Exception: pass
S=Image.new('RGB',(1920,175*(-(-len(T)//8))));[S.paste(i,(k%8*240,k//8*175)) for k,i in enumerate(T)];S.save('res/oru2/planche.jpg',quality=82);open('res/oru2/fini.txt','w').write(str(len(L)))
