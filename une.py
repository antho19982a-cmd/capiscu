import urllib.request,json,os,io,time
from PIL import Image
UA={'User-Agent':'capiscu.fr'}
L=[z for z in json.load(open('res/lamparo/pano.json')) if z['fov']==360 and z['m']<45][:16]
os.makedirs('res/lamparo/p360',exist_ok=True)
for z in L:
    for k in range(3):
        try:
            b=urllib.request.urlopen(urllib.request.Request(z['a']['hd'],headers=UA),timeout=90).read();i=Image.open(io.BytesIO(b)).convert('RGB')
            print(z['id'],i.size);i.thumbnail((8192,4096));i.save('res/lamparo/p360/'+z['id'][:8]+'.jpg',quality=90);break
        except Exception as e: print(e);time.sleep(3)
open('res/lamparo/p360/fini.txt','w').write('ok')
