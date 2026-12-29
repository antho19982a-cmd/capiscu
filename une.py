import urllib.request,json,time,re
L=json.load(open('res/barrettali/liste.json'));n=0
for i in (9,26,0):
    u=re.sub(r'/\d+px-','/3840px-',L[i]['m'].split('?')[0]);time.sleep(12)
    try:open(f'res/barrettali/o{i}.jpg','wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'capiscu.fr/1.0 (https://capiscu.fr/)'}),timeout=90).read());n+=1
    except Exception as x:print(i,x)
open('res/barrettali/ok','w').write(str(n))
