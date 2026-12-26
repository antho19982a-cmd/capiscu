import json,urllib.request as U,urllib.parse as P,os,time,re
H={'User-Agent':'capiscu.fr/1.0 (antho19982a-cmd@users.noreply.github.com)'}
def g(u):
    for k in range(6):
        try:return U.urlopen(U.Request(u,headers=H),timeout=90).read()
        except Exception as e:print('ERR',u[:90],e);time.sleep(10)
L=json.load(open('res/souseau/liste.json'))
for n in(0,21,23):
    d=g(L[n]['url'].split('?')[0])
    if d:open(f'res/souseau/o{n}.jpg','wb').write(d)
D=[]
for q in ('krill Meganyctiphanes','Northern krill','Antarctic krill swimming','Euphausia','fin whale size','Fin whale svg','Balaenoptera physalus drawing','fin whale illustration'):
    r=json.loads(g('https://commons.wikimedia.org/w/api.php?'+P.urlencode(dict(action='query',format='json',generator='search',gsrsearch=q,gsrnamespace=6,gsrlimit=15,prop='imageinfo',iiprop='url|size|user|mime|extmetadata',iiurlwidth=900))) or '{}')
    for p in r.get('query',{}).get('pages',{}).values():
        i=p['imageinfo'][0];m=i.get('extmetadata',{});c=lambda k:re.sub('<[^>]+>','',m.get(k,{}).get('value','') or '').strip()[:200]
        if not i.get('mime','').startswith('image') or any(x['t']==p['title'] for x in D):continue
        D.append(dict(n=len(D),t=p['title'],w=i['width'],h=i['height'],lic=c('LicenseShortName'),art=c('Artist'),desc=c('ImageDescription'),url=i['url'],th=i.get('thumburl')))
    time.sleep(3)
os.makedirs('res/krill',exist_ok=True)
for x in D:
    d=g(x['th']) if x['th'] else None
    if d:open(f"res/krill/{x['n']:03}.img",'wb').write(d)
    time.sleep(.4)
open('res/krill/liste.json','w').write(json.dumps(D,ensure_ascii=False,indent=0));print(len(D))
