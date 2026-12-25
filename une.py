import json,urllib.request as U,urllib.parse as P,os
H={'User-Agent':'capiscu.fr/1.0 (antho19982a-cmd@users.noreply.github.com)'}
def g(u): return U.urlopen(U.Request(u,headers=H),timeout=60).read()
q=P.urlencode(dict(action='query',generator='search',gsrsearch='Catenacciu',gsrnamespace=6,gsrlimit=50,prop='imageinfo',iiprop='url|size|user|extmetadata',format='json'))
r=json.loads(g('https://commons.wikimedia.org/w/api.php?'+q))
os.makedirs('res/une',exist_ok=True);L=[]
for p in r['query']['pages'].values():
    i=p['imageinfo'][0];m=i['extmetadata'];l=(p['title'],i['width'],i['height'],i['user'],m.get('LicenseShortName',{}).get('value'),m.get('DateTimeOriginal',{}).get('value'),i['url']);print(l);L.append(l)
    if 'iresa' in i['user'] or 'iresa' in m.get('Artist',{}).get('value',''):
        open('res/une/'+os.path.basename(P.unquote(i['url'])).replace(' ','_'),'wb').write(g(i['url']))
open('res/une/liste.json','w').write(json.dumps(L,ensure_ascii=False,indent=1))
