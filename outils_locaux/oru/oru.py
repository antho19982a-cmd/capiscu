s=open('/home/claude/flash/demain/v.py').read(); exec(s[:s.index('# 1 avalanche')])
import io
from PIL import Image,ImageCms
D='/home/claude/flash/oru/';im=Image.open('/home/claude/rech/res/oru2/oru.jpg')
im=ImageCms.profileToProfile(im,ImageCms.ImageCmsProfile(io.BytesIO(im.info['icc_profile'])),ImageCms.createProfile('sRGB'),outputMode='RGB')
a=np.asarray(im)[:,:,::-1].copy();h_=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);h_[...,1]=cv2.convertScaleAbs(h_[...,1],alpha=.86);a=cv2.cvtColor(h_,cv2.COLOR_HSV2BGR)
# X, sans texte
H=int(2288*9/16);cv2.imwrite(D+'twitter-oru.jpg',cv2.resize(a[40:40+H],(1920,1080),interpolation=cv2.INTER_AREA),[1,95])
sc=.585;c=cv2.resize(a,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA);x0=int(.505*c.shape[1]-540);c=c[:,x0:x0+1080]
CR=','.join(str(int(v)) for v in c[:14].mean((0,1))[::-1])
u='data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',c,[1,96])[1]).decode()
b=(f'<div style="position:absolute;inset:0;background:#071E22"></div><img src="{u}" style="position:absolute;left:0;top:26px">'
 f'<div style="position:absolute;left:0;top:0;width:1080px;height:120px;background:linear-gradient(180deg,rgb({CR}) 0,rgb({CR}) 28px,rgba({CR},0) 120px)"></div>'
 +'<div style="position:absolute;left:0;top:0;width:1080px;height:1350px;background:linear-gradient(0deg,rgb(7,30,34) 0,rgb(7,30,34) 29%,rgba(7,30,34,.97) 38%,rgba(7,30,34,.88) 45%,rgba(7,30,34,.62) 52%,rgba(7,30,34,.24) 60%,rgba(7,30,34,0) 68%)"></div>'
 +f'<div style="position:absolute;right:58px;top:54px;filter:drop-shadow(0 0 8px rgba(0,0,0,.4))">{wm2(40,W)}</div>'
 +'<div style="position:absolute;left:57px;top:706px;display:flex;align-items:baseline;gap:20px;color:#fff;white-space:nowrap"><span style="font-size:54px;font-weight:800;letter-spacing:-.035em;line-height:1">Monte d’Oru</span><span style="font-size:33px;font-weight:500;letter-spacing:-.015em;opacity:.92">Dimanche 27 décembre 2026</span></div>'
 +T('Une personne survit<br>à une glissade de près<br>de 200 mètres',54,776,104,800,K,-.048,1.02)
 +T('Légèrement blessée, elle n’avait pas le matériel<br>adapté à la neige dure, selon les gendarmes',57,1118,43,700,'#fff',-.028,1.18)
 +T('Ils jugent les crampons d’alpinisme et le piolet indispensables',58,1230,34,500,'#fff',-.015,1.2,'opacity:.92')
 +T('PGHM de Corse. Photo d’archive Pierre Bona, Wikimedia Commons, CC BY-SA 3.0, recadrée.',58,1296,20,500,'#fff',0,1.2,'opacity:.8'))
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':1080,'height':1350}); pg.set_content(doc(N,W,FT+b)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
    pg.screenshot(path=D+'facebook-oru.jpg',type='jpeg',quality=95); br.close()
