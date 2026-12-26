import json,urllib.request as U,time
H={'User-Agent':'capiscu.fr/1.0 (antho19982a-cmd@users.noreply.github.com)'}
L=json.load(open('res/baleine/liste.json'))
for n in(0,5):
    for k in range(5):
        try:open(f'res/baleine/o{n}.jpg','wb').write(U.urlopen(U.Request(L[n]['url'].split('?')[0],headers=H),timeout=90).read());break
        except Exception as e:print(e);time.sleep(8)
