import urllib.request,json
L=json.load(open('res/croisiere/liste.json'))
for i in (0,1,2,4,5,6,7,8):
    open(f'res/croisiere/o{i}.jpg','wb').write(urllib.request.urlopen(urllib.request.Request(L[i]['u'],headers={'User-Agent':'capiscu.fr (contact via site)'}),timeout=90).read())
open('res/croisiere/ok','w').write('1')
