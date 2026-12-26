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
IDX=0
def fil(n,top):
    # le bateau avance vers la baleine, slide apres slide
    a,b=330,748;x=a+(b-a)*(n-1)/(len(F)-1);y=top+31
    return (f'<svg style="position:absolute;left:0;top:0;overflow:visible" width="1080" height="200"><path d="M{x+88:.0f} {y}H892" stroke="{CR}" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round" opacity=".55"/>'
     +(f'<path d="M{a-6} {y}H{x-6:.0f}" stroke="{K}" stroke-width="4" stroke-linecap="round"/>' if n>1 else '')+hydro(x,y-30,80,K)+'</svg>'+rq(902,y-13,106,CR))
def cadre(H,lien,t,ts,b,bs,so,fond=''):
    # renvoie html, fin du titre, haut du texte
    ig=H<1500;top=76 if ig else 270;ty=(top+76)+(70 if lien else 14);n=t.count('<br>')+1;fin=ty+n*ts*1.02;nb=b.count('<br>')+1
    sy=H-(52 if ig else 300);bas=sy-34-nb*bs*1.22
    o=f'<div style="position:absolute;left:72px;top:{top}px">{wm2(38,CR)}</div>'
    if IDX:o+=fil(IDX,top)
    lien=lien.rstrip('.')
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
_g=cv2.imread('/home/claude/rech/res/krill/020.img',-1);_g=cv2.resize(_g,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC)
_t=(((_g[...,3].astype(float)/255)*(255-_g[...,:3].mean(2))) if _g.shape[2]==4 else 255-_g.mean(2));_t=(_t>90).astype(np.uint8)
_c=sorted(cv2.findContours(cv2.dilate(_t,np.ones((5,5),np.uint8)),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=lambda k:-cv2.boundingRect(k)[2])
def _svg(k,pas):
    k=k[:,0,:].astype(float);n=len(k);g=np.exp(-np.arange(-12,13)**2/40.);g/=g.sum();q=np.stack([np.convolve(np.r_[k[-12:,a],k[:,a],k[:12,a]],g,'valid') for a in(0,1)],1)
    return q[::pas]
_B=_svg(_c[0],6);_P=_svg(_c[1],4);bx,by_=_B.min(0);bw_,bh_=np.ptp(_B,0)
_in=_t.copy();_m=np.zeros_like(_t);cv2.drawContours(_m,[_c[0]],-1,1,-1);_m=cv2.erode(_m,np.ones((3,3),np.uint8),iterations=24);_in=_in*_m
_li=[_svg(k,3) for k in cv2.findContours(_in,cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE)[0] if len(k)>90]
dd=lambda q:'M'+'L'.join(f'{(a-bx):.0f} {(b-by_):.0f}' for a,b in q)+'Z'
DB,DP,DL=dd(_B),dd(_P),' '.join(dd(q) for q in _li);print('baleine',bw_,bh_,'plongeur',np.ptp(_P,0),len(_li))
def rq(x,y,w,c,op=1,det=0):
    return f'<svg style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;opacity:{op};overflow:visible" width="{w:.0f}" height="{w*AS:.0f}" viewBox="0 0 {bw_:.0f} {bh_:.0f}"><path fill="{c}" d="{DB}"/>'+(f'<path fill="#0C3B42" fill-rule="evenodd" d="{DL}"/>' if det else '')+(f'<path fill="{K}" d="{DP}"/>' if det else '')+'</svg>'
AS=bh_/bw_
FONDI=f'<div style="position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 52%,#12525B 0,#0C3B42 45%,rgb({D}) 100%)"></div>'
def crop(f,cx,cy,larg,rap,net=.5,con=1.):
    im=cv2.imread(R+f);h,w=im.shape[:2];L=int(min(larg*w,h*rap));A=int(L/rap);x=int(min(max(cx*w-L/2,0),w-L));y=int(min(max(cy*h-A/2,0),h-A));c=im[y:y+A,x:x+L]
    if con!=1:c=np.clip((c.astype(np.float32)-c.mean())*con+c.mean(),0,255).astype(np.uint8)
    return c
def scotch(x,y,w,h,a,n):
    rng=np.random.RandomState(n);g=[(0,k*h/9+(4 if k%2 else 0)*0) for k in range(10)]
    L=[(rng.uniform(0,7),k*h/8) for k in range(9)];D_=[(w-rng.uniform(0,7),h-k*h/8) for k in range(9)]
    P=' '.join(f'{a_:.1f},{b_:.1f}' for a_,b_ in L[::-1][::-1][:1]+[(w-3,0)]+D_[::-1]+[(3,h)]+L[::-1])
    return f'<svg style="position:absolute;left:{x-w/2:.0f}px;top:{y-h/2:.0f}px;transform:rotate({a}deg);filter:drop-shadow(0 3px 5px rgba(0,0,0,.28))" width="{w}" height="{h}"><defs><linearGradient id="sc{n}" x1="0" x2="1" y1="0" y2=".25"><stop offset="0" stop-color="#F3E7C6" stop-opacity=".86"/><stop offset=".45" stop-color="#FBF3DC" stop-opacity=".78"/><stop offset="1" stop-color="#E9DBB4" stop-opacity=".86"/></linearGradient></defs><polygon points="{P}" fill="url(#sc{n})"/></svg>'
def tirage(im,cx,cy,w,a,n,sc=(.5,0,190,-3),nom='',cred='',haut=0):
    # tirage photo a bord blanc, incline, tenu par un bout de scotch ; w = largeur totale
    b=round(w*.03);iw=w-2*b;ih=round(iw*im.shape[0]/im.shape[1]);h=ih+2*b
    q=cv2.resize(im,(2*iw,2*ih),interpolation=cv2.INTER_AREA if im.shape[1]>2*iw else cv2.INTER_LANCZOS4)
    return f'<div style="position:absolute;left:{cx-w/2:.0f}px;top:{cy-h/2:.0f}px;width:{w}px;height:{h}px;transform:rotate({a}deg)"><div style="position:absolute;inset:0;background:#FBF9F4;box-shadow:0 2px 5px rgba(0,0,0,.35),0 26px 48px rgba(0,0,0,.5)"></div><img src="{uri(q,96)}" style="position:absolute;left:{b}px;top:{b}px;width:{iw}px;height:{ih}px">'+(f'<div style="position:absolute;left:{b}px;right:{b}px;bottom:{b}px;height:110px;background:linear-gradient(0deg,rgba(0,0,0,.72),rgba(0,0,0,0))"></div><div style="position:absolute;left:{b+18}px;bottom:{b+12}px;font-size:32px;font-weight:800;color:#fff;letter-spacing:-.02em">{nom}</div><div style="position:absolute;right:{b+16}px;{"top" if haut else "bottom"}:{b+14}px;font-size:22px;font-weight:700;color:#fff;text-shadow:0 1px 6px rgba(0,0,0,.9),0 0 2px rgba(0,0,0,.8)">{cred}</div>' if cred else '')+f'{scotch(sc[0]*w,sc[1]+4,sc[2],54,sc[3],n)}</div>'
AER='Isabelle Cheret, Ifremer, CC BY 4.0'
def s1(H):
    o,ty,fin,bas=cadre(H,'','Un bateau pouvant atteindre<br>65 km/h est prévu en Corse<br>'+C('Il pourrait être mortel<br>pour les baleines'),78,'Il relierait Bastia à l’Italie au printemps 2027,<br>à travers le sanctuaire marin Pelagos.',43,'Sources : Vanderlaan et Taggart, 2007 ; Corse Net Infos.<br>Photos d’illustration, un autre hydroptère, Petr Vykoukal, CC BY 2.5, et un rorqual au Groenland, Aqqa Rosing-Asvid, CC BY 2.0, recadrées.')
    k=1 if H>1400 else .9;m=(fin+bas)/2+6
    return FONDI+tirage(crop('o5.jpg',.55,.45,.78,1.5),668,m+62*k,int(700*k),2.4,1,(.6,0,180,4))+tirage(crop('../bateau/o0.jpg',.46,.55,.66,1.45),330,m-84*k,int(545*k),-3.2,2,(.45,0,160,-4))+o
def s4b(H):
    o,ty,fin,bas=cadre(H,'Des bateaux blessent déjà des baleines.','Des cachalots portent<br>'+C('des marques d’hélices'),94,'Survivor a le dos entaillé par une hélice. Athos<br>a perdu une partie de la queue. Ces 2 cachalots<br>ont été vus '+C('en Méditerranée en 2026')+'.',46,'Photos V&amp;F Sarano / Longitude 181, avec leur accord. L’association fait partie des signataires de la tribune contre la grande vitesse.<br>Elle ne précise pas la cause de la blessure d’Athos.')
    m=(fin+bas)/2+8;k=1 if H<1500 else 1.05;cr='© V&amp;F Sarano / Longitude 181'
    return FONDI+tirage(crop('../l181/05.img',.45,.5,.98,2.15),500,m-132*k,int(820*k),-2,11,(.3,0,180,-3),'Survivor',cr,1)+tirage(crop('../l181/06.img',.5,.5,.99,1.72),655,m+146*k,int(630*k),2.4,12,(.72,0,160,3),'Athos',cr)+o
def s2(H):
    o,ty,fin,bas=cadre(H,'2 espèces sont surtout concernées.','Le rorqual et le cachalot<br>'+C('sont en danger ici'),88,'Le rorqual est le 2e plus grand animal du monde.<br>Il y en aurait environ '+C('3 300')+' en Méditerranée,<br>et environ '+C('2 700')+' cachalots.',45,'Sources : UICN ; campagne Accobams de 2018, estimations, de 1 700 à 4 100 cachalots.<br>Dessin d’après Chris Huh, CC BY-SA 3.0. Photo prise à l’île Maurice, Gabriel Barathieu, Wikimedia Commons, CC BY-SA 2.0.')
    k=(bas-fin)/640;w=860;y=fin+34*k;h=w*AS;pw=610 if H<1500 else 700
    o+=rq(72,y+16,w,CR,1,1);ym=y+h+34
    o+=tx(ym,'Rorqual, jusqu’à 20 m, avec un '+C('plongeur')+' à la même échelle',32,CR,700)
    o+=tx((ym+44+bas)/2-46,'Cachalots,<br>une mère<br>et son petit',34,CR,700,72,1.2)
    return FONDI+tirage(crop('../souseau/o0.jpg',.5,.5,.97,1.9),1010-pw/2,(ym+44+bas)/2+10,pw,1.6,3,(.5,0,170,-2))+o
def s3(H):
    o,ty,fin,bas=cadre(H,'Un autre géant partage sa mer.','Le cachalot aussi<br>'+C('est en danger ici'),112,'Il en resterait moins de '+C('2 500')+' en Méditerranée.<br>Entre 2 plongées, il doit respirer à la surface,<br>là où passent les bateaux.',47,'Source : UICN. Photo d’illustration, une mère et son petit à l’île Maurice, Gabriel Barathieu, Wikimedia Commons, CC BY-SA 2.0.')
    return FONDI+tirage(crop('../souseau/o0.jpg',.5,.5,.97,1.62),540,(fin+bas)/2+12,905,-1.6,6,(.5,0,210,3))+o
def s3b(H):
    o,ty,fin,bas=cadre(H,'Leur rôle compte pour toute la mer.','Les baleines nourrissent<br>'+C('ce qui nourrit les poissons'),84,'Leurs déjections apportent du fer et de<br>l’azote au plancton. Il nourrit le krill, puis<br>les poissons, puis les dauphins.',50,'Source : Baleines en direct.<br>Krill, Øystein Paulsen, CC BY-SA 3.0. Dauphin bleu et blanc en mer Ligure, Wanax01, CC BY-SA 4.0. Wikimedia Commons, recadrées.')
    m=(fin+bas)/2+8;k=1 if H<1500 else 1.06
    return FONDI+tirage(crop('../krill/k3.jpg',.5,.5,.99,1.62),430,m-62*k,int(690*k),-2.6,7,(.45,0,180,-3))+tirage(crop('../souseau/o21.jpg',.52,.45,.9,1.5),745,m+128*k,int(520*k),3,8,(.5,0,150,3))+o
def s4(H):
    o,ty,fin,bas=cadre(H,'Et d’autres n’y survivent pas.',C('Jusqu’à 33 rorquals')+'<br>seraient tués par an',96,'L’estimation va '+C('de 17 à 33')+' pour le nord-ouest<br>de la Méditerranée. Le rorqual et le cachalot<br>y sont classés en danger.',46,'Source : Sèbe et autres, Ocean and Coastal Management, 2023, d’après les échouages de 2012 à 2018 ; UICN.<br>17 avec les seules collisions confirmées, 33 avec les collisions suspectées.')
    n=5;g=936/n;L=7;w=g*.9;p=min((bas-fin-90)/L,w*AS+46);y0=(fin+bas)/2-(p*L-(p-w*AS))/2
    for i in range(33):o+=rq(72+i%n*g,y0+i//n*p,w,K if i<17 else CR,1 if i<17 else .62)
    y=y0+6*p+w*.135-40
    o+=tx(y,'<span style="color:'+K+'">17, estimation basse</span><br>33, estimation haute',32,CR,700,72+3*g+10,1.2)
    return FONDI+o
KM=1.852;PL=lambda k:1/(1+math.exp(-(-4.886+.414*k/KM)))
def hydro(x,y,w,c):
    # petit hydroptere stylise, (x,y) coin haut gauche
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({w/200:.3f})"><path fill="{c}" d="M2 44H196C190 58 176 66 160 68H22C12 66 6 58 2 44ZM26 40L34 22H150L176 40ZM60 18L66 6H112L122 18ZM84 3V-12H88V3Z"/><path stroke="{c}" stroke-width="6" stroke-linecap="round" fill="none" d="M44 68L36 88M24 88H60M150 66L160 88M142 88H178"/></g>'
def s5(H):
    ig=H<1500
    o,ty,fin,bas=cadre(H,'Or la vitesse aggrave le choc.','Plus un bateau va vite,<br>'+C('plus une collision risque<br>d’être mortelle'),84,'La courbe montre le risque de mort en cas<br>de choc. Près des baleines, il est recommandé<br>d’aller '+C('entre 19 et 24 km/h')+', sans obligation.',46,'Source : Vanderlaan et Taggart, 2007, courbe calculée d’après leur modèle, tracé jusqu’à 44 km/h dans l’étude et prolongé ici en pointillé.<br>Vitesse recommandée depuis 2023 par l’Organisation maritime internationale là où des baleines sont signalées.')
    x0,x1=118,1010;yt=fin+150;yb=bas-84;X=lambda k:x0+(x1-x0)*k/70;Y=lambda p:yb-(yb-yt)*p
    pts=[(X(k/2),Y(PL(k/2))) for k in range(0,141)];ln='L'.join(f'{a:.1f} {b:.1f}' for a,b in pts)
    v=f'<defs><linearGradient id="ga" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{K}" stop-opacity=".62"/><stop offset="1" stop-color="{K}" stop-opacity=".06"/></linearGradient></defs>'
    for p in(0,.5,1):v+=f'<path d="M{x0} {Y(p):.0f}H{x1}" stroke="{CR}" stroke-width="{2.5 if p==0 else 1.5}" opacity="{.6 if p==0 else .22}"/>'
    v+=f'<path d="M{x0} {yb}L{ln}L{x1} {yb}Z" fill="url(#ga)"/>'
    for a,b,c in((19,24,CR),(28,41,CR)):v+=f'<rect x="{X(a):.0f}" y="{Y(1):.0f}" width="{X(b)-X(a):.0f}" height="{yb-Y(1):.0f}" fill="{c}" opacity="{.26 if a==19 else .13}"/>'
    la='L'.join(f'{a:.1f} {b:.1f}' for a,b in pts[:89]);v+=f'<path d="M{la}" stroke="{K}" stroke-width="9" fill="none" stroke-linejoin="round" stroke-linecap="round"/><path d="M{pts[88][0]+16:.1f} {Y(1):.1f}H{x1}" stroke="{K}" stroke-width="8" stroke-dasharray="1 19" stroke-linecap="round"/><path d="M{X(65):.0f} {Y(1):.0f}V{yb}" stroke="{CR}" stroke-width="3" stroke-dasharray="4 9" opacity=".7"/>'
    for k in(16,22,28,44,65):v+=f'<circle cx="{X(k):.0f}" cy="{Y(PL(k)):.0f}" r="11" fill="{CR}" stroke="#0C3B42" stroke-width="4"/>'
    v+=hydro(X(65)-62,Y(1)-86,118,CR)
    lb=''
    def m(x,y,t,z=32,c=CR,al='c',w=700):return tx(y,t,z,c,w,x,1.08,'text-align:'+{'c':'center','l':'left','r':'right'}[al]+';transform:translateX('+{'c':'-50%','l':'0','r':'-100%'}[al]+')')
    lb+=m(X(16)-20,Y(PL(16))-48,'2 sur 10',40,CR,'r',800)+m(X(22)-20,Y(PL(22))-46,'5 sur 10',40,CR,'r',800)+m(X(28)-20,Y(PL(28))-46,'8 sur 10',40,CR,'r',800)
    lb+=m(X(41.5),Y(1)-62,'presque 10 sur 10',40,CR,'c',800)
    lb+=m(x0,yt-96,'Baleines tuées<br>en cas de choc',32,CR,'l',600)
    for k in(0,16,22,28,44,65):lb+=m(X(k),yb+10,f'{k}',32,CR,'c',700)
    lb+=m(X(65)+27,yb+16,'km/h',24,CR,'l',600)
    lb+=m(X(34.5),yb-92,'Ferry<br>classique',28,CR,'c',700)+m(X(26.2)-8,yb-40,'conseillé',24,CR,'r',700)+m(X(63.4),yb-92,'Cors’<br>Express',28,CR,'r',700)
    return FONDI+f'<svg style="position:absolute;left:0;top:0" width="1080" height="{H}">{v}</svg>'+lb+o
def s5b(H):
    o,ty,fin,bas=cadre(H,'Et plus il va vite, moins il reste de temps.','50 mètres parcourus<br>'+C('en moins de 3 secondes'),92,'C’est le temps avant le choc si une baleine<br>reste sur la route du bateau. À la vitesse<br>recommandée, il est presque 3 fois plus long.',47,'Calcul de Capiscu, 50 m parcourus à vitesse constante. Il ne dit pas si la baleine peut réagir à temps.<br>Vitesse moyenne d’un ferry, 33 km/h, d’après le Groupe de recherche sur les cétacés.')
    blk=(bas-fin-34)/3;v='';lb='';x0=72;L=640/8.2
    for i,(n,kmh,sec,c) in enumerate((('À 22 km/h, la vitesse recommandée',22,'8 secondes',CR),('À 33 km/h, un ferry classique',33,'5 secondes',CR),('À 65 km/h, Cors’Express',65,'moins de 3',K))):
        t=50/(kmh/3.6);y=fin+34+i*blk;w=t*L;h=min(92,blk*.46)
        lb+=tx(y,n,40,CR,700)
        v+=f'<rect x="{x0}" y="{y+58:.0f}" width="{w:.0f}" height="{h:.0f}" rx="8" fill="{c}" opacity="{1 if i==2 else .92}"/>'
        if i==2:v+=hydro(x0+26,y+58+h*.5-22,104,'#0C3B42')
        lb+=tx(y+58+h/2-34,sec,58,c,800,x0+w+24,1.12)
    return FONDI+f'<svg style="position:absolute;left:0;top:0" width="1080" height="{H}">{v}</svg>'+lb+o
cot=[np.array([ex(a,b) for a,b in p]) for p in json.load(open('/home/claude/flash/cetaces/cote.json')) if len(p)>3]
def s6(H):
    o,ty,fin,bas=cadre(H,'Et le projet est en zone protégée.','La Corse est au cœur<br>'+C('du sanctuaire Pelagos'),96,C('3 lignes')+' le traverseraient depuis Bastia.<br>L’intérêt du projet est le temps gagné, 2 h 15<br>pour Livourne contre environ 4 h 30 en ferry.',46,'Sources : Cors’Express, comparateurs de ferries pour la durée habituelle, Natural Earth, accord Pelagos.<br>Tracés indicatifs, durées annoncées par la compagnie.')
    A,B=fin+30,bas-10;S=4;c0=ex(9.35,42.75);lar=6.75*728.18;sc=1080/lar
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
    Z=np.zeros((H_,W_),np.uint8);q=np.array([[(ex(a,b)[0]-c0[0])*sc*S+540*S,(ex(a,b)[1]-c0[1])*sc*S+(A+B)/2*S] for a,b in ((6.0983,43.0283),(8.2,40.9667),(9.5217,41.155),(11.5167,42.3567),(11.9,44.6),(6.0983,44.6))]);cv2.fillPoly(Z,[np.round(q*16).astype(np.int32)],255,cv2.LINE_AA,4)
    co_=np.zeros((H_,W_),np.uint8)
    for u_ in cote:cv2.fillPoly(co_,[np.round((u_*sc*S+np.array([540*S-c0[0]*sc*S,(A+B)/2*S-c0[1]*sc*S]))*16).astype(np.int32)],255,cv2.LINE_AA,4)
    Zf=(Z/255.*(1-co_/255.))[...,None];im=im*(1-Zf*.68)+np.array([0x9C,0x98,0x30],np.float32)*Zf*.68;ct_=np.zeros((H_,W_),np.uint8);cv2.polylines(ct_,[np.round(q[:2]*16).astype(np.int32),np.round(q[2:4]*16).astype(np.int32)],False,255,5*S,cv2.LINE_AA,4);ct_=(ct_/255.*(1-co_/255.))[...,None];im=im*(1-ct_)+np.array([0xEA,0xF6,0xFF],np.float32)*ct_;cc_=(co_/255.)[...,None]*.3;im=im*(1-cc_)+np.array([0xEA,0xF6,0xFF],np.float32)*cc_
    im=im*(1-k)+np.array([0x50,0x4A,0x1E],np.float32)*k;im=cv2.resize(im.astype(np.uint8),(1080,H),interpolation=cv2.INTER_AREA)
    pt=lambda lo,la:tuple(v/S for v in P(lo,la))
    b=pt(9.455,42.70);sv=''
    for (lo,la),(ql,qa) in (((10.29,43.54),(9.95,43.05)),((8.92,44.38),(9.62,43.55)),((11.76,42.08),(10.5,42.44))):
        e_=pt(lo,la);q=pt(ql,qa);sv+=f'<path d="M{b[0]:.1f} {b[1]:.1f}Q{q[0]:.1f} {q[1]:.1f} {e_[0]:.1f} {e_[1]:.1f}" fill="none" stroke="{K}" stroke-width="6" stroke-linecap="round"/><circle cx="{e_[0]:.1f}" cy="{e_[1]:.1f}" r="8" fill="{CR}"/>'
    sv+=f'<circle cx="{b[0]:.1f}" cy="{b[1]:.1f}" r="10" fill="{CR}"/>'
    def lab(lo,la,t,u,dx,dy,al='l',sz=36):
        x,y=pt(lo,la);tr='' if al=='l' else 'transform:translateX(-100%)';sh='text-align:'+('left' if al=='l' else 'right')
        return tx(y+dy,t+(f'<br><span style="font-size:29px;font-weight:600">{u}</span>' if u else ''),sz,CR,800,x+dx,1.1,tr+';'+sh)
    lb=lab(10.29,43.54,'Livourne','2 h 15',20,-26)+lab(8.92,44.38,'Gênes','3 h 30',-22,-10,'r')+lab(11.76,42.08,'Civitavecchia','3 h 15',90,18,'r')+lab(9.455,42.70,'Bastia','',-22,-24,'r',42)+lab(6.72,43.33,'Sanctuaire Pelagos','créé pour les baleines<br>et les dauphins',0,0,'l',34)
    return f'<div style="position:absolute;inset:0;background:rgb({D})"></div><img src="{uri(im)}" style="position:absolute;left:0;top:0"><svg style="position:absolute;left:0;top:0" width="1080" height="{H}">{sv}</svg><div style="position:absolute;inset:0;background:{fondu(fin-70,fin+36,bas-70,bas+20)}"></div>'+lb+o
def _pic(k,cx,cy,z):
    # pictogrammes dessines dans un carre de 200, centre en (cx,cy)
    T='#0F434B';W=f'stroke="{CR}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    if k=='jour':
        g=f'<path d="M58 92A42 42 0 0 1 142 92Z" fill="{K}"/>'
        for a in(180,216,252,288,324,360):
            r=math.radians(a);d=4 if a in(180,360) else 0
            g+=f'<path d="M{100+58*math.cos(r):.1f} {92+58*math.sin(r)-d:.1f}L{100+80*math.cos(r):.1f} {92+80*math.sin(r)-d:.1f}" stroke="{K}" stroke-width="10" stroke-linecap="round"/>'
        g+=f'<path d="M4 114C20 101 36 101 52 114S84 127 100 114S132 101 148 114S180 127 196 114" {W}/>'
        e=172/bw_;g+=f'<g transform="translate(14 138) scale({e:.4f})" opacity=".62"><path fill="{CR}" d="{DB}"/></g>'
    elif k=='equipage':
        g=(f'<path fill="{CR}" d="M46 42H82V60L94 118A40 40 0 1 1 14 122L38 62ZM154 42H118V60L106 118A40 40 0 1 0 186 122L162 62Z"/><rect x="84" y="70" width="32" height="38" rx="6" fill="{CR}"/>'
           f'<circle cx="54" cy="128" r="27" fill="{T}"/><circle cx="146" cy="128" r="27" fill="{T}"/><circle cx="54" cy="128" r="17" fill="{K}"/><circle cx="146" cy="128" r="17" fill="{K}"/>')
    elif k=='positions':
        e=74/bw_
        g=(f'<path fill="{CR}" d="M100 186C70 146 48 118 48 84A52 52 0 1 1 152 84C152 118 130 146 100 186Z"/><g transform="translate(63 {84-37*AS:.1f}) scale({e:.4f})"><path fill="{T}" d="{DB}"/></g>')
        for d,o_ in((0,1),(20,.6)):g+=f'<path d="M{32-d} {52-d*.6:.0f}A{58+d} {58+d} 0 0 0 {32-d} {116+d*.6:.0f}M{168+d} {52-d*.6:.0f}A{58+d} {58+d} 0 0 1 {168+d} {116+d*.6:.0f}" stroke="{K}" stroke-width="9" stroke-linecap="round" fill="none" opacity="{o_}"/>'
    else:
        g=(f'<path d="M100 104L42 190H158Z" fill="{K}" opacity=".5"/><path d="M34 62L76 78M166 62L124 78" {W}/><path d="M34 62V46M166 62V46" {W}/><path d="M4 44H64M136 44H196" {W}/>'
           f'<rect x="66" y="64" width="68" height="34" rx="14" fill="{CR}"/><circle cx="100" cy="106" r="17" fill="{CR}"/><circle cx="100" cy="106" r="8" fill="{K}"/>')
    return f'<g transform="translate({cx-z/2:.0f} {cy-z/2:.0f}) scale({z/200:.3f})">{g}</g>'
def _bal(x,y,w,c,op=1):
    e=w/bw_;return f'<g transform="translate({x:.0f} {y:.0f}) scale({e:.4f})" opacity="{op}"><path fill="{c}" d="{DB}"/></g>'
def _mer(x,y,w,h,n):
    # surface de l'eau, vagues, et eau qui s'efface vers le bas
    p=w/8;d=f'M{x} {y}'+''.join(f'q{p/2:.1f} {(-9 if k%2==0 else 9)} {p:.1f} 0' for k in range(8))
    return f'<defs><linearGradient id="me{n}" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#3FA7B0" stop-opacity=".5"/><stop offset="1" stop-color="#3FA7B0" stop-opacity="0"/></linearGradient><linearGradient id="mh{n}"><stop offset="0" stop-color="#000"/><stop offset=".14" stop-color="#fff"/><stop offset=".86" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="mk{n}" maskUnits="userSpaceOnUse" x="{x-5}" y="{y-20:.0f}" width="{w+10}" height="{h+30:.0f}"><rect x="{x-5}" y="{y-20:.0f}" width="{w+10}" height="{h+30:.0f}" fill="url(#mh{n})"/></mask></defs><path d="{d}V{y+h}H{x}Z" fill="url(#me{n})" mask="url(#mk{n})"/><path d="{d}" stroke="{CR}" stroke-width="5" fill="none" stroke-linecap="round"/>'
def _ferry(x,y,w,c):
    return f'<g transform="translate({x:.0f} {y:.0f}) scale({w/100:.3f})"><path fill="{c}" d="M2 30H98L88 48H12ZM16 14H78V27H12ZM28 2H60V11H26ZM66 0H74V12H66Z"/></g>'
def _fl(x0,x1,y):
    return f'<path d="M{x0} {y:.0f}H{x1}M{x0+20} {y-18:.0f}L{x0} {y:.0f}L{x0+20} {y+18:.0f}M{x1-20} {y-18:.0f}L{x1} {y:.0f}L{x1-20} {y+18:.0f}" stroke="{CR}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
def _duo(H,lien,t,ts,b,bs,so,L):
    o,ty,fin,bas=cadre(H,lien,t,ts,b,bs,so);v='';x=72;W_=936
    blk=(bas-fin-26)/2;sh=min(235,blk-216)
    for i,(k,a,st,d) in enumerate(L):
        y=fin+36+i*blk;t_=y+64;ea=t_+sh*.46
        o+=tx(y,a,48,CR,800,x,1.1)+tx(y+8,st,38,K,800,1008,1.1,'transform:translateX(-100%)')+tx(t_+sh+(2 if k!='positions' else 12),d,38,CR,600,x,1.2)
        if k!='positions':v+=_mer(x,ea,W_,sh*.54,k)
        if k=='jour':
            v+=hydro(x+30,ea-84,182,CR)+f'<circle cx="905" cy="{ea-58:.0f}" r="28" fill="{K}"/>'+''.join(f'<path d="M{905+41*math.cos(q):.1f} {ea-58+41*math.sin(q):.1f}L{905+56*math.cos(q):.1f} {ea-58+56*math.sin(q):.1f}" stroke="{K}" stroke-width="8" stroke-linecap="round"/>' for q in [z*math.pi/4 for z in range(8)])
            v+=f'<path d="M{x+236} {ea-42:.0f}H812" stroke="{CR}" stroke-width="6" stroke-dasharray="2 17" stroke-linecap="round"/>'+_bal(400,ea+28,440,K)
        elif k=='equipage':
            v+=hydro(x+20,ea-84,182,CR)+_bal(770,ea-36,218,K)+_fl(300,745,ea+62)
            o+=tx(ea-98,'1 km',74,K,800,522,1.05,'transform:translateX(-50%)')
        elif k=='positions':
            for q in range(21):v+=_ferry(x+q%7*137,t_+14+q//7*(sh*.32),110,CR)
        else:
            dx,dy=800,t_-14
            v+=hydro(x+20,ea-84,182,CR)+f'<path d="M{dx} {dy+66}L{dx-120} {t_+sh:.0f}H{dx+120}Z" fill="{K}" opacity=".3"/>'+_bal(dx-112,ea+34,224,K)+_fl(300,650,ea+62)
            v+=f'<g transform="translate({dx-78} {dy-16}) scale(.78)"><path d="M34 62L76 78M166 62L124 78M34 62V46M166 62V46M4 44H64M136 44H196" stroke="{CR}" stroke-width="10" stroke-linecap="round" fill="none"/><rect x="62" y="62" width="76" height="40" rx="16" fill="{CR}"/><circle cx="100" cy="108" r="15" fill="{CR}"/></g>'
            o+=tx(ea-98,'100 m',74,K,800,476,1.05,'transform:translateX(-50%)')
    return FONDI+f'<svg style="position:absolute;left:0;top:0" width="1080" height="{H}">{v}</svg>'+o
def s7a(H):
    return _duo(H,'Que propose la compagnie ?','D’abord, mieux<br>'+C('repérer les baleines'),92,'',2,'Source : Corse Net Infos. Durée calculée à 65 km/h, vitesse maximale du bateau. Dessins sans échelle.',
        (('jour','Naviguer de jour','Faisable','On voit mieux, mais une baleine<br>juste sous l’eau peut rester invisible.'),('equipage','Former l’équipage','Faisable','À 65 km/h, le bateau parcourt<br>1 km en moins d’1 minute.')))
def s7c(H):
    return _duo(H,'2 autres outils sont prévus.','Ensuite, anticiper<br>'+C('leur présence'),92,'L’efficacité de ces 4 mesures reste à démontrer<br>dans les conditions de navigation prévues.',42,'Sources : Corse Net Infos ; étude Quiet-Oceans pour le WWF, été 2018, dans les zones à risque.<br>Durée calculée à 65 km/h, vitesse maximale du bateau. Dessins sans échelle.',
        (('positions','Partager les positions','Existe déjà','Dans une étude de 2018, les 21 navires<br>équipés suivis n’avaient pas ralenti.'),('drone','Utiliser un drone','À l’essai','À 65 km/h, le bateau parcourt ces<br>100 mètres en moins de 6 secondes.')))
def s7(H):
    o,ty,fin,bas=cadre(H,'Selon l’accord international Accobams,','si on ne peut pas contourner<br>les baleines, '+C('ralentir est<br>la seule mesure prouvée'),78,'Cet accord protège les cétacés en Méditerranée.<br>'+C('Cors’Express')+' promet d’adapter sa vitesse si une<br>baleine est repérée. Des mesures officielles<br>sont attendues '+C('d’ici mars 2027')+'.',44,'Sources : Accobams, accord de protection des cétacés, résolution 8.18, 2022, sur les chocs mortels ; Corse Net Infos ; préfecture maritime.<br>Photo d’illustration, un autre hydroptère, Petr Vykoukal, Wikimedia Commons, CC BY 2.5, recadrée.')
    return FONDI+tirage(crop('../bateau/o0.jpg',.47,.55,.86,1.62),540,(fin+bas)/2+12,740,2,5,(.5,0,200,-3))+o
def s8(H):
    o,ty,fin,bas=cadre(H,'Pour l’instant, rien n’est décidé.','Des mesures attendues<br>'+C('d’ici mars 2027'),94,'On ne sait pas encore si la vitesse des bateaux<br>sera limitée pour protéger les baleines.',46,'Sources : préfecture maritime de la Méditerranée, Corse Net Infos.<br>Rorqual vu du ciel en Méditerranée, '+AER+', recadrée.')
    L=(('23 novembre 2026','Une commission est créée<br>pour protéger les cétacés.',CR),('D’ici mars 2027','Elle doit proposer<br>ses premières mesures.',K),('Printemps 2027','Cors’Express vise ses<br>premières traversées.',CR))
    blk=(bas-fin-50)/3;y0=fin+44;sv=f'<path d="M92 {y0+30:.0f}V{y0+2*blk+30:.0f}" stroke="{CR}" stroke-width="4" opacity=".45"/>'
    for i,(a,b,c) in enumerate(L):
        y=y0+i*blk;sv+=f'<circle cx="92" cy="{y+30:.0f}" r="17" fill="{c}" stroke="#0C3B42" stroke-width="6"/>';o+=tx(y,a,52,c,800,146,1.1)+tx(y+62,b,42,CR,600,146,1.18)
    return FONDI+f'<svg style="position:absolute;left:0;top:0" width="1080" height="{H}">{sv}</svg>'+tirage(crop('o1.jpg',.445,.49,.27,.78),838,(fin+bas)/2+6,352,3,9,(.5,0,140,-3))+o
F=[s1,s4b,s4,s5,s6,s7a,s7c,s7]
if __name__=='__main__':
    with sync_playwright() as p:
        br=p.chromium.launch()
        def cap(pg,f):
            pg.screenshot(path='/tmp/te/x.png');cv2.imwrite(f,cv2.resize(cv2.imread('/tmp/te/x.png'),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),[1,96])
        for nom,H in (('instagram',1440),('tiktok',1920)):
            pg=br.new_page(viewport={'width':1080,'height':H},device_scale_factor=2)
            for i,f in enumerate(F,1):
                IDX=i
                pg.set_content(doc(N,W,FT+f(H)).replace('height:1350px',f'height:{H}px'));pg.evaluate('document.fonts.ready');pg.wait_for_timeout(200)
                r=pg.evaluate("[...document.querySelectorAll('.t')].map(e=>[e.textContent.slice(0,22),Math.round(e.getBoundingClientRect().right)]).filter(x=>x[1]>1030)")
                if r:print(nom,i,'LARGE',r)
                cap(pg,O+f'baleines-{nom}-{i}.jpg')
        IDX=0
        pg=br.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2);pg.set_content(doc(N,W,FT+s1(1350)));pg.evaluate('document.fonts.ready');pg.wait_for_timeout(200);cap(pg,O+'baleines-facebook.jpg');pg.set_content(doc(N,W,FT+s5(1350)));pg.evaluate('document.fonts.ready');pg.wait_for_timeout(200);cap(pg,O+'baleines-facebook-2.jpg')
        br.close()
    for nom,H in (('instagram',1440),('tiktok',1920)):
        h=int(H*.5);P=np.full((2*(h+10),6*550,3),255,np.uint8)
        for i in range(len(F)):P[(i//6)*(h+10):(i//6)*(h+10)+h,(i%6)*550:(i%6)*550+540]=cv2.resize(cv2.imread(O+f'baleines-{nom}-{i+1}.jpg'),(540,h),interpolation=cv2.INTER_AREA)
        P[h+10:h+10+int(1350*.5) if nom=='instagram' else h+10+675,5*550:5*550+540]=cv2.resize(cv2.imread(O+'baleines-facebook.jpg'),(540,675),interpolation=cv2.INTER_AREA)
        cv2.imwrite(f'/tmp/te/bc-{nom}.png',P)
