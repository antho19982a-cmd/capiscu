import urllib.request,urllib.parse,json,os,io,time
from PIL import Image,ImageDraw
os.makedirs('res/oru',exist_ok=True);UA={'User-Agent':'capiscu.fr (contact via site)'}
def get(u,t=60):
    for k in range(3):
        try: return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=t).read()
        except Exception as e: er=e;time.sleep(3)
    print(u[:140],er)
def com(p):
    r=get('https://commons.wikimedia.org/w/api.php?format=json&'+urllib.parse.urlencode(p));return json.loads(r) if r else {}
P={}
Q=[dict(generator='search',gsrsearch=q,gsrnamespace=6,gsrlimit=50) for q in ("Monte d'Oro Corse","Monte d'Oru","Monte d'Oro neige","Monte d'Oro Vizzavona","Monte d'Oro Corsica snow","Vizzavona neige")]
Q+=[dict(generator='categorymembers',gcmtitle="Category:Monte d'Oro (Corse)",gcmtype='file',gcmlimit=100),dict(generator='categorymembers',gcmtitle="Category:Monte d'Oro",gcmtype='file',gcmlimit=100),dict(generator='geosearch',ggscoord='42.1397|9.1081',ggsradius=6000,ggslimit=100,ggsnamespace=6)]
for g in Q: P.update(com(dict(action='query',prop='imageinfo',iiprop='url|size|extmetadata',iiurlwidth=500,**g)).get('query',{}).get('pages',{}))
L=[]
for i,x in P.items():
    if 'imageinfo' not in x: continue
    f=x['imageinfo'][0];m=f['extmetadata']
    if f['width']<1400 or not x['title'].lower().endswith(('jpg','jpeg','png')): continue
    L.append(dict(t=x['title'],w=f['width'],h=f['height'],u=f['url'],th=f.get('thumburl'),a=m.get('Artist',{}).get('value','')[:200],l=m.get('LicenseShortName',{}).get('value'),d=m.get('DateTimeOriginal',{}).get('value','')[:30],desc=m.get('ImageDescription',{}).get('value','')[:200]))
json.dump(L,open('res/oru/liste.json','w'),ensure_ascii=False);T=[]
for k,x in enumerate(L[:90]):
    b=get(x['th'])
    try:i=Image.open(io.BytesIO(b)).convert('RGB');i.thumbnail((300,220));ImageDraw.Draw(i).text((6,6),str(k),fill='red',font_size=26);T.append(i)
    except Exception: pass
S=Image.new('RGB',(1860,225*(-(-len(T)//6))));[S.paste(i,(k%6*310,k//6*225)) for k,i in enumerate(T)];S.save('res/oru/planche.jpg',quality=82);open('res/oru/fini.txt','w').write(str(len(L)))
