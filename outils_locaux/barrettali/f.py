s=open('/home/claude/flash/demain/v.py').read(); exec(s[:s.index('# 1 avalanche')])
from PIL import Image,ImageOps
D='/home/claude/flash/barrettali/';im=ImageOps.exif_transpose(Image.open('/mnt/user-data/uploads/aa9e557b-image.jpg')).convert('RGB');print(im.size)
a=np.asarray(im)[:,:,::-1].copy();cv2.imwrite(D+'twitter-pompiers.jpg',a,[1,95])
f=1.12*1080/a.shape[1];c=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC);y0=int(.115*c.shape[0]);x0=int(.5*(c.shape[1]-1080));c=c[y0:,x0:x0+1080]
h=c.shape[0];print(h,'grimpeur y',890/1122*(h+y0)-y0)
u='data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',c,[1,96])[1]).decode()
F0='14,11,13'
b=(f'<div style="position:absolute;inset:0;background:rgb({F0})"></div><img src="{u}" style="position:absolute;left:0;top:0">'
 f'<div style="position:absolute;inset:0;background:linear-gradient(0deg,rgb({F0}) 0,rgb({F0}) 32%,rgba({F0},.93) 38%,rgba({F0},.68) 43%,rgba({F0},.3) 48%,rgba({F0},0) 55%)"></div>'
 f'<div style="position:absolute;right:58px;top:54px;filter:drop-shadow(0 0 8px rgba(0,0,0,.45))">{wm2(44,W)}</div>'
 +T(f'Un grimpeur<br><span style="color:{K}">suspendu dans le vide</span><br>est secouru de nuit<br>à Barrettali',55,744,102,800,'#fff',-.047,1.02,'text-shadow:0 2px 24px rgba(0,0,0,.45)')
 +T('Lundi 28 décembre, 2 personnes étaient bloquées<br>sur une falaise. Elles sont indemnes.',58,1180,41,600,'#fff',-.022,1.22)
 +T('Informations et photo des pompiers de Haute-Corse.',58,1300,19,500,'#fff',0,1.2,'opacity:.8'))
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':1080,'height':1350}); pg.set_content(doc(N,W,FT+b)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
    pg.screenshot(path=D+'facebook-pompiers.jpg',type='jpeg',quality=95); br.close()
