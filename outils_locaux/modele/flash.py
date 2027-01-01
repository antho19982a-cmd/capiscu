"""Visuel flash en une commande. python3 flash.py conf.json
conf : sortie, photo, x (0 à 1), sat, titre (html, [[mot]] = corail), taille, sous (html), source"""
import sys,json,re
import os;CF=os.path.abspath(sys.argv[1])
s=open('/home/claude/flash/demain/v.py').read(); exec(s[:s.index('# 1 avalanche')])
c_=json.load(open(CF));D=c_['sortie'];F0='7,24,28';img=''
if c_.get('photo'):
    a=cv2.imread(c_['photo']);h_=cv2.cvtColor(a,cv2.COLOR_BGR2HSV);h_[...,1]=cv2.convertScaleAbs(h_[...,1],alpha=c_.get('sat',1));a=cv2.cvtColor(h_,cv2.COLOR_HSV2BGR)
    H,W_=a.shape[:2];f=max(1080/W_,1050/H);c=cv2.resize(a,None,fx=f,fy=f,interpolation=cv2.INTER_AREA if f<1 else cv2.INTER_CUBIC);x=int(c_.get('x',.5)*(c.shape[1]-1080));c=c[:1050,x:x+1080]
    z=np.zeros((1350,1080,3),np.uint8);z[:c.shape[0]]=c
    img='<img src="data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',z,[1,96])[1]).decode()+'" style="position:absolute;left:0;top:0">'
    hw=min(H,int(W_*9/16));y=int(c_.get('y',.5)*(H-hw));cv2.imwrite(D+'twitter.jpg',a[y:y+hw],[1,95])
n=c_['titre'].count('<br>')+1;t=c_.get('taille',92);m=c_['sous'].count('<br>')+1
y=1262-int(m*43*1.24)-30-int(n*t*1.04) if img else 400
b=(f'<div style="position:absolute;inset:0;background:rgb({F0})"></div>{img}'
 +(f'<div style="position:absolute;inset:0;background:linear-gradient(0deg,rgb({F0}) 0,rgb({F0}) 25%,rgba({F0},.96) 33%,rgba({F0},.84) 41%,rgba({F0},.55) 49%,rgba({F0},.2) 57%,rgba({F0},0) 66%)"></div>' if img else '')
 +f'<div style="position:absolute;right:58px;top:54px;filter:drop-shadow(0 0 8px rgba(0,0,0,.45))">{wm2(44,W)}</div>'
 +T(re.sub(r'\[\[(.*?)\]\]',rf'<span style="color:{K}">\1</span>',c_['titre']),55,y,t,800,'#fff',-.047,1.04,'text-shadow:0 2px 24px rgba(0,0,0,.4)')
 +T(c_['sous'],58,y+int(n*t*1.04)+30,43,600,'#fff',-.022,1.24)+T(c_['source'],58,1298,18,500,'#fff',0,1.2,'opacity:.8'))
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={'width':1080,'height':1350}); pg.set_content(doc(N,W,FT+b)); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(300)
    print('largeur max',pg.evaluate("Math.max(...[...document.querySelectorAll('.t')].map(e=>e.getBoundingClientRect().right))"))
    pg.screenshot(path=D+'facebook.jpg',type='jpeg',quality=95); br.close()
