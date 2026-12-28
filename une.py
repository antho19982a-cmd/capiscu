import urllib.request,json
x=json.load(open('res/oru2/liste.json'))[0]
open('res/oru2/oru.jpg','wb').write(urllib.request.urlopen(urllib.request.Request(x['u'],headers={'User-Agent':'capiscu.fr (contact via site)'}),timeout=90).read())
