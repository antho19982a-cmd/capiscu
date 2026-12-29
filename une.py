import urllib.request,urllib.parse,json,os,re,time
O='res/barrettali/';os.makedirs(O,exist_ok=True)
UA={'User-Agent':'capiscu.fr/1.0 (https://capiscu.fr/)'}
def g(u):return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
def api(**k):return json.loads(g('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(format='json',**k))))
D={}
def add(d):
    for p in d.get('query',{}).get('pages',{}).values():
        i=(p.get('imageinfo') or [{}])[0]
        if not i.get('mime','').startswith('image/jpeg') or i['width']<1300:continue
        e=i['extmetadata'];t=lambda n:re.sub('<[^>]+>','',str(e.get(n,{}).get('value','')))[:200]
        D[p['title']]=dict(t=p['title'],w=i['width'],h=i['height'],u=i['url'],m=i.get('thumburl'),lic=t('LicenseShortName'),aut=t('Artist'),desc=t('ImageDescription'),date=t('DateTimeOriginal'))
P=dict(prop='imageinfo',iiprop='url|size|mime|extmetadata',iiurlwidth=500)
for q in ('Barrettali','Giottani Corse','Barrettali falaise','Marine de Giottani','Dragon 2B hélicoptère','EC145 Sécurité civile Corse','EC145 Sécurité civile hélitreuillage'):
    try:add(api(action='query',generator='search',gsrsearch=q,gsrnamespace=6,gsrlimit=25,**P))
    except Exception as x:print(q,x)
    time.sleep(2)
try:add(api(action='query',generator='geosearch',ggscoord='42.875|9.335',ggsradius=5000,ggslimit=60,ggsnamespace=6,**P))
except Exception as x:print(x)
S=list(D.values())[:90]
for i,v in enumerate(S):
    try:open(f'{O}{i:03d}.jpg','wb').write(g(v['m']))
    except Exception as x:print(i,x)
    time.sleep(1)
json.dump(S,open(O+'liste.json','w'),ensure_ascii=False,indent=0)
