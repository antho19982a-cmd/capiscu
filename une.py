import urllib.request,urllib.parse,json,os,re
O='res/croisiere/';os.makedirs(O,exist_ok=True)
UA={'User-Agent':'capiscu.fr (contact via site)'}
def g(u):return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
def api(**k):return json.loads(g('https://commons.wikimedia.org/w/api.php?'+urllib.parse.urlencode(dict(format='json',**k))))
D={}
def add(d):
    for p in d.get('query',{}).get('pages',{}).values():
        i=(p.get('imageinfo') or [{}])[0]
        if not i.get('mime','').startswith('image/jpeg'):continue
        e=i['extmetadata'];t=lambda n:re.sub('<[^>]+>','',str(e.get(n,{}).get('value','')))[:260]
        D[p['title']]=dict(t=p['title'],w=i['width'],h=i['height'],u=i['url'],m=i.get('thumburl'),lic=t('LicenseShortName'),aut=t('Artist'),desc=t('ImageDescription'),date=t('DateTimeOriginal'))
P=dict(prop='imageinfo',iiprop='url|size|mime|extmetadata',iiurlwidth=640)
for q in ('cruise ship Ajaccio','paquebot Ajaccio','bateau de croisière Ajaccio','MSC Ajaccio ship','Costa Ajaccio ship','AIDA Ajaccio ship','Kreuzfahrtschiff Ajaccio','Mein Schiff Ajaccio','port Ajaccio paquebot 2023','Hafen Ajaccio Schiff','Ajaccio harbour cruise','Marella Ajaccio','ship smoke funnel Ajaccio','fumée navire port Corse','AIDAcosma','cruise ship smoke funnel port'):
    try:add(api(action='query',generator='search',gsrsearch=q,gsrnamespace=6,gsrlimit=40,**P))
    except Exception as x:print(q,x)
for c in ('Port of Ajaccio','Ships in Ajaccio','Cruise ships in Ajaccio','Ships at Ajaccio','Harbour of Ajaccio','Port d\'Ajaccio','Cruise ships in Corsica','Ships in Corsica'):
    try:add(api(action='query',generator='categorymembers',gcmtitle='Category:'+c,gcmtype='file',gcmlimit=200,**P))
    except Exception as x:print(c,x)
L=[v for v in D.values() if v['w']>=1400];
K=[v for v in L if re.search('ajaccio|aiacciu',(v['t']+v['desc']).lower())]
R=[v for v in L if v not in K and re.search('smoke|fum|funnel|aidacosma',(v['t']+v['desc']).lower())][:40]
print(len(L),len(K),len(R))
S=(K+R)[:230]
for i,v in enumerate(S):
    try:open(f'{O}{i:03d}.jpg','wb').write(g(v['m']))
    except Exception as x:print(i,x)
json.dump(S,open(O+'liste.json','w'),ensure_ascii=False,indent=0)
