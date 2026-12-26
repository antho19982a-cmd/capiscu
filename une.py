import json,urllib.request as U,time
H={'User-Agent':'capiscu.fr/1.0 (antho19982a-cmd@users.noreply.github.com)'}
L=json.load(open('res/bateau/liste.json'))
for k in range(6):
    try:open('res/bateau/o0.jpg','wb').write(U.urlopen(U.Request(L[0]['url'].split('?')[0],headers=H),timeout=90).read());break
    except Exception as e:print(e);time.sleep(8)
