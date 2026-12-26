import json,urllib.request as U,urllib.parse as P,os,time,re
H={'User-Agent':'capiscu.fr/1.0 (antho19982a-cmd@users.noreply.github.com)'}
def g(u):
    for k in range(5):
        try:return U.urlopen(U.Request(u,headers=H),timeout=60).read()
        except Exception as e:print('ERR',u[:90],e);time.sleep(6)
os.makedirs('res/baleine',exist_ok=True);D={}
for q in ('fin whale Mediterranean','rorqual commun Méditerranée','Balaenoptera physalus Corsica','Balaenoptera physalus Corse','fin whale Pelagos sanctuary','Balaenoptera physalus Ligurian Sea','balenottera comune','Corsica whale','Corse baleine','cachalot Méditerranée','sperm whale Mediterranean','dauphin Corse mer','Balaenoptera physalus','Cors Express Christine L','hydrofoil Corsica Bastia ferry'):
    r=json.loads(g('https://commons.wikimedia.org/w/api.php?'+P.urlencode(dict(action='query',format='json',generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=20,prop='imageinfo|coordinates',iiprop='url|size|user|extmetadata',iiurlwidth=640))) or '{}')
    for p in r.get('query',{}).get('pages',{}).values():
        i=p['imageinfo'][0];m=i.get('extmetadata',{});c=lambda k:re.sub('<[^>]+>','',m.get(k,{}).get('value','') or '').strip()[:260]
        if i['width']<1500:continue
        D[p['title']]=dict(t=p['title'],w=i['width'],h=i['height'],lic=c('LicenseShortName'),art=c('Artist'),date=c('DateTimeOriginal'),desc=c('ImageDescription'),co=p.get('coordinates'),url=i['url'],th=i.get('thumburl'))
    time.sleep(1)
L=list(D.values())
for n,x in enumerate(L):
    x['n']=n;d=g(x['th']) if x['th'] else None
    if d:open(f'res/baleine/{n:03}.jpg','wb').write(d)
    time.sleep(.3)
open('res/baleine/liste.json','w').write(json.dumps(L,ensure_ascii=False,indent=0));print(len(L))
