import json,urllib.request as U,urllib.parse as P,os,time,re
H={'User-Agent':'capiscu.fr/1.0 (antho19982a-cmd@users.noreply.github.com)'}
def g(u):
    for k in range(5):
        try:return U.urlopen(U.Request(u,headers=H),timeout=90).read()
        except Exception as e:print('ERR',u[:90],e);time.sleep(6)
os.makedirs('res/souseau',exist_ok=True);D={}
for q in ('fin whale underwater','Balaenoptera physalus underwater','sperm whale underwater','Physeter macrocephalus underwater','cachalot sous l’eau','sperm whale mother calf Mauritius Barathieu','sperm whale Mediterranean','sperm whales sleeping','Meganyctiphanes norvegica','krill swarm underwater','northern krill','plankton Mediterranean underwater','whale ship bow sea aerial','Pelagos Sanctuary','Bastia port','Bastia ferry sea','whale and ship'):
    r=json.loads(g('https://commons.wikimedia.org/w/api.php?'+P.urlencode(dict(action='query',format='json',generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=16,prop='imageinfo',iiprop='url|size|user|extmetadata',iiurlwidth=640))) or '{}')
    for p in r.get('query',{}).get('pages',{}).values():
        i=p['imageinfo'][0];m=i.get('extmetadata',{});c=lambda k:re.sub('<[^>]+>','',m.get(k,{}).get('value','') or '').strip()[:260]
        if i['width']<1500:continue
        D.setdefault(p['title'],dict(q=q,t=p['title'],w=i['width'],h=i['height'],lic=c('LicenseShortName'),art=c('Artist'),date=c('DateTimeOriginal'),desc=c('ImageDescription'),url=i['url'],th=i.get('thumburl')))
    time.sleep(1)
L=list(D.values())
for n,x in enumerate(L):
    x['n']=n;d=g(x['th']) if x['th'] else None
    if d:open(f'res/souseau/{n:03}.jpg','wb').write(d)
    time.sleep(.25)
open('res/souseau/liste.json','w').write(json.dumps(L,ensure_ascii=False,indent=0));print(len(L))
