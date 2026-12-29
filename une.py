import urllib.request,json,re
L=json.load(open('res/ajaccio/liste.json'));u=re.sub(r'/\d+px-','/3840px-',L[10]['m'].split('?')[0])
open('res/ajaccio/o10.jpg','wb').write(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'capiscu.fr/1.0 (https://capiscu.fr/)'}),timeout=90).read())
