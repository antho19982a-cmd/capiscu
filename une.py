import json,urllib.request as U,urllib.parse as P,os,time
H={'User-Agent':'capiscu.fr/1.0 (antho19982a-cmd@users.noreply.github.com)'}
def g(u):
    for k in range(4):
        try:return U.urlopen(U.Request(u,headers=H),timeout=60).read()
        except Exception as e:print('ERR',u[:90],e);time.sleep(8)
def api(h,**k):
    r=json.loads(g(f'https://{h}/w/api.php?'+P.urlencode(dict(k,action='query',format='json'))) or '{}')
    if 'query' not in r:print(h,k,str(r)[:400])
    return r.get('query',{}).get('pages',{}).values()
os.makedirs('res/une',exist_ok=True);T=set();I=dict(prop='imageinfo',iiprop='url|size|user|extmetadata')
for q in ('Catenacciu','Catenacciu Sartène','Tiresa Sartène procession','Sartène Vendredi saint'):
    for p in api('commons.wikimedia.org',generator='search',gsrsearch=q,gsrnamespace=6,gsrlimit=50):T.add(p['title'])
for h,t in (('fr.wikipedia.org','Catenacciu'),('fr.wikipedia.org','U Catenacciu'),('fr.wikipedia.org','Sartène')):
    for p in api(h,generator='images',titles=t,gimlimit=100,redirects=1):T.add(p['title'].replace('Fichier:','File:'))
L=[];T=sorted(T)
for a in range(0,len(T),40):
    for p in api('commons.wikimedia.org',titles='|'.join(T[a:a+40]),**I):
        if not p.get('imageinfo'):continue
        i=p['imageinfo'][0];m=i.get('extmetadata',{});ar=m.get('Artist',{}).get('value','')
        l=(p['title'],i['width'],i['height'],i['user'],m.get('LicenseShortName',{}).get('value'),i['url']);print(l);L.append(l)
        if 'iresa' in i['user']+ar:
            d=g(i['url'])
            if d:open('res/une/'+os.path.basename(P.unquote(P.urlparse(i['url']).path)).replace(' ','_'),'wb').write(d)
open('res/une/liste.json','w').write(json.dumps(L,ensure_ascii=False,indent=1))
