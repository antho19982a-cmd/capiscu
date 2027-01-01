import urllib.request,urllib.parse,json,os,re,time
O='res/propriano/';os.makedirs(O,exist_ok=True)
UA={'User-Agent':'capiscu.fr/1.0 (https://capiscu.fr/)'}
def g(u):return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40).read()
def api(**k):return json.loads(g('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(format='json',**k))))
D={}
P=dict(prop='imageinfo',iiprop='url|size|mime|extmetadata',iiurlwidth=1280)
for k in (dict(generator='search',gsrsearch='Propriano plage',gsrnamespace=6,gsrlimit=20),dict(generator='search',gsrsearch='Propriano golfe Valinco',gsrnamespace=6,gsrlimit=20),dict(generator='categorymembers',gcmtitle='Category:Propriano',gcmtype='file',gcmlimit=40)):
    d=api(action='query',**k,**P)
    if 'query' not in d:print(str(d)[:200])
    for p in d.get('query',{}).get('pages',{}).values():
        i=(p.get('imageinfo') or [{}])[0]
        if i.get('mime')!='image/jpeg' or i['width']<1280:continue
        e=i['extmetadata'];t=lambda n:re.sub('<[^>]+>','',str(e.get(n,{}).get('value','')))[:160]
        D[p['title']]=dict(t=p['title'],w=i['width'],h=i['height'],m=i.get('thumburl'),u=i['url'],lic=t('LicenseShortName'),aut=t('Artist'),desc=t('ImageDescription'),date=t('DateTimeOriginal'))
    time.sleep(1)
S=list(D.values())[:24];print(len(D))
for i,v in enumerate(S):
    try:open(f'{O}{i:03d}.jpg','wb').write(g(v['m']))
    except Exception as x:print(i,x)
    time.sleep(1)
json.dump(S,open(O+'liste.json','w'),ensure_ascii=False,indent=0)
