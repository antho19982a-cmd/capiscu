s=open('/home/claude/flash/demain/v.py').read(); exec(s[:s.index('# 1 avalanche')])
import os,json,re
from playwright.sync_api import sync_playwright
R='/home/claude/rech/res/baleine/';O='/home/claude/flash/cetaces/carrousel/';os.makedirs(O,exist_ok=True)
D='7,30,34';CR='#FFF6EA';C=lambda t:f'<span style="color:{K}">{t}</span>'
OM='text-shadow:0 2px 16px rgba(4,20,23,.6),0 0 3px rgba(4,20,23,.45)'
uri=lambda im,q=94:'data:image/jpeg;base64,'+base64.b64encode(cv2.imencode('.jpg',im,[1,q])[1]).decode()
ss=lambda t:t*t*t*(t*(6*t-15)+10)
def fondu(a,b,c,d):
    L=[f'rgb({D}) 0',f'rgb({D}) {a:.0f}px']+[f'rgba({D},{1-ss(i/16):.4f}) {a+(b-a)*i/16:.1f}px' for i in range(1,17)]
    c=max(c,b);L+=[f'rgba({D},{ss(i/16):.4f}) {c+(d-c)*i/16:.1f}px' for i in range(17)]
    return 'linear-gradient(180deg,'+','.join(L)+f',rgb({D}) 100%)'
def tx(y,t,sz=48,c=CR,w=700,x=72,lh=1.22,e=''):return f'<div class="t" style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;font-size:{sz}px;line-height:{lh};font-weight:{w};letter-spacing:-.025em;color:{c};white-space:nowrap;{OM};{e}">{t}</div>'
def cadre(H,lien,t,ts,b,bs,so,fond=''):
    # renvoie html, fin du titre, haut du texte
    ig=H<1500;top=76 if ig else 270;ty=(top+76)+(70 if lien else 14);n=t.count('<br>')+1;fin=ty+n*ts*1.02;nb=b.count('<br>')+1
    sy=H-(52 if ig else 300);bas=sy-34-nb*bs*1.22
    o=f'<div style="position:absolute;left:72px;top:{top}px">{wm2(38,CR)}</div>'
    if lien:o+=tx(top+74,lien,52,CR,700,72,1.1)
    o+=f'<div class="t" style="position:absolute;left:70px;top:{ty}px;font-size:{ts}px;line-height:1.02;font-weight:800;letter-spacing:-.045em;color:{CR};white-space:nowrap;{OM}">{t}</div>'
    o+=tx(bas,b,bs)+f'<div class="t" style="position:absolute;left:72px;top:{sy-6}px;font-size:{14 if ig else 15}px;font-weight:500;color:{CR};opacity:.75;white-space:nowrap">{so}</div>'
    return o,ty,fin,bas
def photo(H,f,sc,fx,fy,dy,a,ap,bp,lien,t,ts,b,bs,so):
    o,ty,fin,bas=cadre(H,lien,t,ts,b,bs,so);im=cv2.imread(R+f);h,w=im.shape[:2]
    if f=='o2.jpg':im=np.clip((im.astype(np.float32)-128)*1.22+122,0,255)*np.float32([.95,1,1.02]);im=np.clip(im,0,255).astype(np.uint8)
    if H>1500:sc*=1.12
    m=(fin+bas)/2+dy;x=540-fx*w*sc;y=m-fy*h*sc;x=min(0,max(1080-w*sc,x))
    g=cv2.warpAffine(cv2.GaussianBlur(im,(0,0),max(.01,.42/sc)) if sc<.6 else im,np.float32([[sc,0,x],[0,sc,y]]),(1080,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    top=max(y,ty-40);bot=min(y+h*sc-4,bas+260)
    return f'<div style="position:absolute;inset:0;background:rgb({D})"></div><img src="{uri(g)}" style="position:absolute;left:0;top:0"><div style="position:absolute;inset:0;background:{fondu(max(top,ty-60),fin+a,bas-ap,min(bot,bas+bp))}"></div>'+o
AS=138/406
FONDI=f'<div style="position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 52%,#12525B 0,#0C3B42 45%,rgb({D}) 100%)"></div>'
def rq(x,y,w,c,op=1):
    # rorqual de profil : corps long, petite dorsale tres en arriere, queue horizontale vue de biais
    f='#0C3B42'
    return f'''<svg style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;opacity:{op}" width="{w:.0f}" height="{w*AS:.0f}" viewBox="0 0 406 138"><path fill="{c}" d="M5 74C8 50 58 31 130 30C196 29 244 41 282 54C284 44 291 37 303 34C300 44 302 53 309 61C332 65 345 57 350 42C335 38 323 27 318 11C337 11 352 18 360 31C368 16 383 8 402 7C399 25 387 38 369 43C364 72 338 91 298 95C240 112 150 120 90 109C40 101 4 92 5 74Z"/><path fill="{c}" d="M112 106C120 124 140 136 166 137C163 123 156 112 146 105Z"/><path d="M10 80C36 76 64 78 90 86" stroke="{f}" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M30 96C70 104 110 105 150 100M48 91C80 96 110 96 140 92" stroke="{f}" stroke-width="2.6" fill="none" stroke-linecap="round" opacity=".7"/><circle cx="98" cy="68" r="4.2" fill="{f}"/></svg>'''

def crop(f,cx,cy,larg,rap,net=.5,con=1.):
    im=cv2.imread(R+f);h,w=im.shape[:2];L=int(larg*w);A=int(L/rap);x=int(min(max(cx*w-L/2,0),w-L));y=int(min(max(cy*h-A/2,0),h-A));c=im[y:y+A,x:x+L]
    if con!=1:c=np.clip((c.astype(np.float32)-c.mean())*con+c.mean(),0,255).astype(np.uint8)
    return c
def scotch(x,y,w,h,a,n):
    rng=np.random.RandomState(n);g=[(0,k*h/9+(4 if k%2 else 0)*0) for k in range(10)]
    L=[(rng.uniform(0,7),k*h/8) for k in range(9)];D_=[(w-rng.uniform(0,7),h-k*h/8) for k in range(9)]
    P=' '.join(f'{a_:.1f},{b_:.1f}' for a_,b_ in L[::-1][::-1][:1]+[(w-3,0)]+D_[::-1]+[(3,h)]+L[::-1])
    return f'<svg style="position:absolute;left:{x-w/2:.0f}px;top:{y-h/2:.0f}px;transform:rotate({a}deg);filter:drop-shadow(0 3px 5px rgba(0,0,0,.28))" width="{w}" height="{h}"><defs><linearGradient id="sc{n}" x1="0" x2="1" y1="0" y2=".25"><stop offset="0" stop-color="#F3E7C6" stop-opacity=".86"/><stop offset=".45" stop-color="#FBF3DC" stop-opacity=".78"/><stop offset="1" stop-color="#E9DBB4" stop-opacity=".86"/></linearGradient></defs><polygon points="{P}" fill="url(#sc{n})"/></svg>'
def tirage(im,cx,cy,w,a,n,sc=(.5,0,190,-3)):
    # tirage photo a bord blanc, incline, tenu par un bout de scotch ; w = largeur totale
    b=round(w*.03);iw=w-2*b;ih=round(iw*im.shape[0]/im.shape[1]);h=ih+2*b
    q=cv2.resize(im,(2*iw,2*ih),interpolation=cv2.INTER_AREA if im.shape[1]>2*iw else cv2.INTER_LANCZOS4)
    return f'<div style="position:absolute;left:{cx-w/2:.0f}px;top:{cy-h/2:.0f}px;width:{w}px;height:{h}px;transform:rotate({a}deg)"><div style="position:absolute;inset:0;background:#FBF9F4;box-shadow:0 2px 5px rgba(0,0,0,.35),0 26px 48px rgba(0,0,0,.5)"></div><img src="{uri(q,96)}" style="position:absolute;left:{b}px;top:{b}px;width:{iw}px;height:{ih}px">{scotch(sc[0]*w,sc[1]+4,sc[2],54,sc[3],n)}</div>'
AER='Isabelle Cheret, Ifremer, CC BY 4.0'
def s1(H):
    o,ty,fin,bas=cadre(H,'','Au large de la Corse,<br>les bateaux rapides<br>'+C('menacent les baleines'),98,'À 28 km/h, un choc tue '+C('8 baleines sur 10')+'.<br>De nouvelles lignes iraient jusqu’à '+C('65 km/h')+'.',50,'Sources : Vanderlaan et Taggart, 2007 ; Corse Net Infos.<br>Photos d’illustration, rorqual au Groenland, Aqqa Rosing-Asvid, CC BY 2.0, et un autre hydroptère, Petr Vykoukal, CC BY 2.5, recadrées.')
    k=1 if H>1400 else .9;m=(fin+bas)/2+10
    return FONDI+tirage(crop('o5.jpg',.53,.45,.86,1.5),482,m-36*k,int(800*k),-2.4,1,(.46,0,200,-4))+tirage(crop('../bateau/o0.jpg',.48,.56,.62,1.45),806,m+196*k,int(410*k),4.2,2,(.5,0,130,3))+o
def s2(H):
    o,ty,fin,bas=cadre(H,'Dans la mer qui nous entoure,','vit le 2e plus grand<br>'+C('animal du monde'),112,'Le rorqual commun mesure jusqu’à 20 m<br>et peut vivre 90 ans. C’est la seule baleine<br>à fanons installée en Méditerranée.',50,'Source : Miraceti. Rorqual commun dans le sanctuaire Pelagos en 2013, José Antonio, Wikimedia Commons, CC BY 3.0, retouchée.')
    return FONDI+tirage(crop('o2.jpg',.485,.63,.76,1.6,con=1.25),540,(fin+bas)/2+14,880,1.8,3,(.5,0,210,-2))+o
def s3(H):
    o,ty,fin,bas=cadre(H,'Le protéger, c’est protéger la mer.','Il nourrit ce qui<br>'+C('nourrit les poissons'),108,'Comme les autres baleines, il rejette du fer<br>et de l’azote. Le plancton s’en sert pour<br>pousser, puis il nourrit toute la chaîne.',50,'Source : Baleines en direct. Rorqual vu du ciel en Méditerranée, '+AER+', recadrée.')
    return FONDI+tirage(crop('o1.jpg',.45,.49,.4,1.5),540,(fin+bas)/2+14,860,-2,4,(.5,0,210,3))+o
def s4(H):
    o,ty,fin,bas=cadre(H,'Mais les bateaux le tuent.',C('33 rorquals')+' meurent<br>percutés chaque année',95,'C’est l’estimation d’une étude de 2023.<br>Il en resterait '+C('3 300')+' en Méditerranée,<br>où l’espèce est classée en danger.',50,'Sources : étude de 2023 citée par Miraceti, pour le nord-ouest de la Méditerranée ; UICN et Accobams, 2021. Estimations.')
    n=5;g=936/n;L=7;w=g*.9;p=min((bas-fin-90)/L,w*AS+46);y0=(fin+bas)/2-(p*L-(p-w*AS))/2
    for i in range(33):o+=rq(72+i%n*g,y0+i//n*p,w,K)
    o+=tx(y0+6*p+w*.135-20,'1 silhouette, 1 rorqual',32,CR,600,72+3*g+8,1.2,'opacity:.8')
    return FONDI+o
def s5(H):
    o,ty,fin,bas=cadre(H,'Tout dépend de la vitesse.','Plus le bateau va vite,<br>'+C('moins elle survit'),96,'Près des baleines, la vitesse conseillée<br>est de '+C('19 à 24 km/h')+'. Aucune règle<br>n’oblige les navires à la respecter.',52,'Sources : Vanderlaan et Taggart, 2007 ; Organisation maritime internationale, 2023. Chances de mourir pour une grande baleine percutée.')
    n=5;g=936/n;w=g*.86;hh=w*AS;blk=(bas-fin-20)/3
    for k,(v,m,l) in enumerate((('À 17 km/h',2,'2 sur 10 meurent'),('À 28 km/h',8,'8 sur 10 meurent'),('Au-delà',10,'presque toutes meurent'))):
        ht=54+22+2*hh+18;y=fin+22+k*blk+(blk-ht)/2
        o+=tx(y,f'{v}, {C(l)}',46)
        for i in range(10):o+=rq(72+i%n*g,y+74+i//n*(hh+18),w,K if i<m else CR,1)
    return FONDI+o
cot=[np.array([ex(a,b) for a,b in p]) for p in json.load(open('/home/claude/flash/cetaces/cote.json')) if len(p)>3]
def s6(H):
    o,ty,fin,bas=cadre(H,'Des lignes plus rapides arrivent.','De Bastia à l’Italie<br>'+C('à 65 km/h'),108,'La compagnie Cors’Express vise le printemps<br>2027. Son bateau irait jusqu’à '+C('65 km/h')+',<br>contre 28 à 41 pour un ferry classique.',47,'Sources : Corse Net Infos, Groupe de recherche sur les cétacés, Natural Earth. Tracés indicatifs. 65 km/h est la vitesse maximale.')
    A,B=fin+30,bas-10;S=4;c0=ex(9.95,42.88);lar=6.1*728.18;sc=1080/lar
    if H>1500:sc*=1.0
    W_,H_=1080*S,int(H*S)
    im,P=relief(c0[0],c0[1],sc*S,W_,H_,540*S,int((A+B)/2*S))
    # terres hors Corse
    T_=np.zeros((H_,W_),np.uint8)
    for p in cot:
        q=(p-np.array(c0))*sc*S+np.array([540*S,(A+B)/2*S])
        lo=p[:,0].mean()
        if q[:,0].max()<0 or q[:,0].min()>W_:continue
        cx_,cy_=q.mean(0) if len(q)<400 else (1e6,1e6);co=(np.array(ex(9.1,42.15))-np.array(c0))*sc*S+np.array([540*S,(A+B)/2*S])
        if np.hypot(cx_-co[0],cy_-co[1])<60*S:continue
        cv2.fillPoly(T_,[np.round(q*16).astype(np.int32)],255,cv2.LINE_AA,4)
    k=(T_/255.)[...,None]
    im=im*(1-k)+np.array([0x50,0x4A,0x1E],np.float32)*k;im=cv2.resize(im.astype(np.uint8),(1080,H),interpolation=cv2.INTER_AREA)
    pt=lambda lo,la:tuple(v/S for v in P(lo,la))
    b=pt(9.455,42.70);sv=''
    for (lo,la),(ql,qa) in (((10.29,43.54),(9.95,43.05)),((8.92,44.38),(9.62,43.55)),((11.76,42.08),(10.5,42.44))):
        e_=pt(lo,la);q=pt(ql,qa);sv+=f'<path d="M{b[0]:.1f} {b[1]:.1f}Q{q[0]:.1f} {q[1]:.1f} {e_[0]:.1f} {e_[1]:.1f}" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/><circle cx="{e_[0]:.1f}" cy="{e_[1]:.1f}" r="8" fill="{CR}"/>'
    sv+=f'<circle cx="{b[0]:.1f}" cy="{b[1]:.1f}" r="10" fill="{CR}"/>'
    def lab(lo,la,t,u,dx,dy,al='l',sz=36):
        x,y=pt(lo,la);tr='' if al=='l' else 'transform:translateX(-100%)';sh='text-align:'+('left' if al=='l' else 'right')
        return tx(y+dy,t+(f'<br><span style="font-size:29px;font-weight:600">{u}</span>' if u else ''),sz,CR,800,x+dx,1.1,tr+';'+sh)
    lb=lab(10.29,43.54,'Livourne','2 h 15',20,-26)+lab(8.92,44.38,'Gênes','3 h 30',-22,-10,'r')+lab(11.76,42.08,'Civitavecchia','3 h 15',-22,-2,'r')+lab(9.455,42.70,'Bastia','',-22,-24,'r',42)
    return f'<div style="position:absolute;inset:0;background:rgb({D})"></div><img src="{uri(im)}" style="position:absolute;left:0;top:0"><svg style="position:absolute;left:0;top:0" width="1080" height="{H}">{sv}</svg><div style="position:absolute;inset:0;background:{fondu(fin-70,fin+36,bas-70,bas+20)}"></div>'+lb+o
def s7(H):
    o,ty,fin,bas=cadre(H,'Faut-il les autoriser ?','Interdire la vitesse<br>'+C('ou guetter les baleines'),92,C('17 organisations')+', dont Mare Vivu en Corse,<br>veulent interdire la grande vitesse. '+C('Cors’Express')+'<br>promet des trajets de jour, un équipage formé<br>et un drone de détection, encore à l’essai.<br>À 17 km/h, 8 baleines sur 10 survivent au choc.',45,'Sources : Corse Net Infos ; Vanderlaan et Taggart, 2007.<br>Photo d’illustration, un autre hydroptère, Petr Vykoukal, Wikimedia Commons, CC BY 2.5, recadrée.')
    return FONDI+tirage(crop('../bateau/o0.jpg',.47,.55,.86,1.62),540,(fin+bas)/2+12,790,2,5,(.5,0,200,-3))+o
F=[s1,s2,s3,s4,s5,s6,s7]
if __name__=='__main__':
    with sync_playwright() as p:
        br=p.chromium.launch()
        def cap(pg,f):
            pg.screenshot(path='/tmp/te/x.png');cv2.imwrite(f,cv2.resize(cv2.imread('/tmp/te/x.png'),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),[1,96])
        for nom,H in (('instagram',1440),('tiktok',1920)):
            pg=br.new_page(viewport={'width':1080,'height':H},device_scale_factor=2)
            for i,f in enumerate(F,1):
                pg.set_content(doc(N,W,FT+f(H)).replace('height:1350px',f'height:{H}px'));pg.evaluate('document.fonts.ready');pg.wait_for_timeout(200)
                r=pg.evaluate("[...document.querySelectorAll('.t')].map(e=>[e.textContent.slice(0,22),Math.round(e.getBoundingClientRect().right)]).filter(x=>x[1]>1030)")
                if r:print(nom,i,'LARGE',r)
                cap(pg,O+f'baleines-{nom}-{i}.jpg')
        pg=br.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2);pg.set_content(doc(N,W,FT+s1(1350)));pg.evaluate('document.fonts.ready');pg.wait_for_timeout(200);cap(pg,O+'baleines-facebook.jpg')
        br.close()
    for nom,H in (('instagram',1440),('tiktok',1920)):
        h=int(H*.5);P=np.full((2*(h+10),4*550,3),255,np.uint8)
        for i in range(7):P[(i//4)*(h+10):(i//4)*(h+10)+h,(i%4)*550:(i%4)*550+540]=cv2.resize(cv2.imread(O+f'baleines-{nom}-{i+1}.jpg'),(540,h),interpolation=cv2.INTER_AREA)
        P[h+10:h+10+int(1350*.5) if nom=='instagram' else h+10+675,3*550:3*550+540]=cv2.resize(cv2.imread(O+'baleines-facebook.jpg'),(540,675),interpolation=cv2.INTER_AREA)
        cv2.imwrite(f'/tmp/te/bc-{nom}.png',P)
