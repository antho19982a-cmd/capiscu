import urllib.request,urllib.error,json,time,re
L=json.load(open('res/croisiere/liste.json'));n=0
for i in (2,0,4,8,6):
    u=re.sub(r'/\d+px-','/2560px-',L[i]['m'].split('?')[0]) if L[i]['w']>2560 else L[i]['u']
    for e in range(4):
        time.sleep(15)
        try:
            open(f'res/croisiere/o{i}.jpg','wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'capiscu.fr/1.0 (https://capiscu.fr/)'}),timeout=90).read());n+=1;break
        except urllib.error.HTTPError as x:
            print(i,x.code,x.headers.get('Retry-After'),u);
            if x.code!=429:break
            time.sleep(min(90,int(x.headers.get('Retry-After') or 45)))
open('res/croisiere/ok','w').write(str(n))
