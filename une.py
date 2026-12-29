import urllib.request,urllib.parse,json,os,re,time
O='res/ajaccio/';os.makedirs(O,exist_ok=True)
UA={'User-Agent':'capiscu.fr/1.0 (https://capiscu.fr/)'}
def g(u):return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
def api(**k):return json.loads(g('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(format='json',**k))))
D={}
def add(d):
    for p in d.get('query',{}).get('pages',{}).values():
        i=(p.get('imageinfo') or [{}])[0]
        if not i.get('mime','').startswith('image/jpeg') or i['width']<1800:continue
        e=i['extmetadata'];t=lambda n:re.sub('<[^>]+>','',str(e.get(n,{}).get('value','')))[:200]
        D[p['title']]=dict(t=p['title'],w=i['width'],h=i['height'],u=i['url'],m=i.get('thumburl'),lic=t('LicenseShortName'),aut=t('Artist'),desc=t('ImageDescription'),date=t('DateTimeOriginal'))
P=dict(prop='imageinfo',iiprop='url|size|mime|extmetadata',iiurlwidth=500)
for q in ('Ajaccio place du Diamant','Ajaccio place de Gaulle','Ajaccio immeuble Diamant','Ajaccio centre-ville vue','Ajaccio front de mer immeubles'):
    try:add(api(action='query',generator='search',gsrsearch=q,gsrnamespace=6,gsrlimit=25,**P))
    except Exception as x:print(q,x)
    time.sleep(2)
try:add(api(action='query',generator='geosearch',ggscoord='41.9183|8.7362',ggsradius=300,ggslimit=50,ggsnamespace=6,**P))
except Exception as x:print(x)
S=[v for v in D.values() if re.search('jaccio',v['t']+v['desc'])][:48]
for i,v in enumerate(S):
    try:open(f'{O}{i:03d}.jpg','wb').write(g(v['m']))
    except Exception as x:print(i,x)
    time.sleep(1)
json.dump(S,open(O+'liste.json','w'),ensure_ascii=False,indent=0)
