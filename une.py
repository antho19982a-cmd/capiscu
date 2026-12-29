import urllib.request,urllib.parse,json,os,re,time
O='res/cannes/';os.makedirs(O,exist_ok=True)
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
def run(**k):
    for e in range(3):
        d=api(action='query',**k,**P)
        if 'query' in d:add(d);return
        print(k.get('gsrsearch') or k.get('gcmtitle'),str(d)[:200]);time.sleep(12)
for q in ('Cannes centre-ville','Cannes rue Antibes','Cannes Croisette','Cannes vieux port'):
    run(generator='search',gsrsearch=q,gsrnamespace=6,gsrlimit=20);time.sleep(4)
for c in ("Rue d'Antibes (Cannes)",'Streets in Cannes','Views of Cannes','Cannes at night'):
    run(generator='categorymembers',gcmtitle='Category:'+c,gcmtype='file',gcmlimit=30);time.sleep(4)
S=[v for v in D.values() if 'annes' in v['t']+v['desc'] and 'estival' not in v['t'] and v['lic']!='Public domain'][:40];print(len(D),len(S))
for i,v in enumerate(S):
    try:open(f'{O}{i:03d}.jpg','wb').write(g(v['m']))
    except Exception as x:print(i,x)
    time.sleep(1)
json.dump(S,open(O+'liste.json','w'),ensure_ascii=False,indent=0)
