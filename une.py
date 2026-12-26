import json,urllib.request as U,urllib.parse as P,os,time,re
H={'User-Agent':'capiscu.fr/1.0 (antho19982a-cmd@users.noreply.github.com)'}
def g(u):
    for k in range(5):
        try:return U.urlopen(U.Request(u,headers=H),timeout=90).read()
        except Exception as e:print('ERR',u[:90],e);time.sleep(6)
os.makedirs('res/bateau',exist_ok=True);D={}
for q in ('Calypso hydrofoil Liberty Lines','Calypso aliscafo Ustica Lines','aliscafo Calypso Trapani','Foilmaster hydrofoil','hydrofoil Liberty Lines Sicily','aliscafo Siremar','Ettore Morace hydrofoil','fin whale blow','fin whale surface','Fin whale Iceland','fin whale Azores','Bastia port ferry aerial','Corsica Ferries Bastia sea'):
    r=json.loads(g('https://commons.wikimedia.org/w/api.php?'+P.urlencode(dict(action='query',format='json',generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=14,prop='imageinfo',iiprop='url|size|user|extmetadata',iiurlwidth=640))) or '{}')
    for p in r.get('query',{}).get('pages',{}).values():
        i=p['imageinfo'][0];m=i.get('extmetadata',{});c=lambda k:re.sub('<[^>]+>','',m.get(k,{}).get('value','') or '').strip()[:260]
        if i['width']<1500:continue
        D.setdefault(p['title'],dict(q=q,t=p['title'],w=i['width'],h=i['height'],lic=c('LicenseShortName'),art=c('Artist'),date=c('DateTimeOriginal'),desc=c('ImageDescription'),url=i['url'],th=i.get('thumburl')))
    time.sleep(1)
L=list(D.values())
for n,x in enumerate(L):
    x['n']=n;d=g(x['th']) if x['th'] else None
    if d:open(f'res/bateau/{n:03}.jpg','wb').write(d)
    time.sleep(.25)
L0=json.load(open('res/baleine/liste.json'))
for n in(19,20,27):
    d=g(L0[n]['url'].split('?')[0])
    if d:open(f'res/baleine/o{n}.jpg','wb').write(d)
open('res/bateau/liste.json','w').write(json.dumps(L,ensure_ascii=False,indent=0));print(len(L))
