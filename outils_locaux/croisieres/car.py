s_=open('/home/claude/flash/cetaces/car.py').read();exec(s_[:s_.index("AER='Isabelle")])
KM=1.852
O='/home/claude/flash/croisieres/envoi/';R='/home/claude/rech/res/croisiere/'
P={int(k):v for k,v in json.load(open('/home/claude/croisieres/donnees.json'))['passagers'].items()}
LNR='M6 47H198L181 68H15C9 62 6 55 6 47ZM22 45L30 33H176L183 45ZM40 31L47 20H166L172 31ZM60 18L65 10H150L155 18ZM84 8L88 -6H102L104 8Z'
def liner(x,y,w,c,op=1):return f'<g transform="translate({x:.0f} {y:.0f}) scale({w/200:.3f})" opacity="{op}"><path fill="{c}" d="{LNR}"/></g>'
def ville(x,y,c):
    g=''.join(f'<rect x="{a}" y="{-h}" width="{l}" height="{h}" rx="2" fill="{c}"/>' for a,l,h in((0,20,26),(23,18,40),(44,22,32),(69,16,48),(88,20,28)))
    g+=''.join(f'<rect x="{a}" y="{b}" width="4" height="5" fill="#0C3B42"/>' for a,b in((28,-34),(34,-34),(28,-24),(34,-24),(73,-42),(79,-42),(73,-32),(79,-32),(73,-22),(79,-22),(50,-26),(57,-26),(50,-16),(57,-16)))
    return f'<g transform="translate({x} {y})">{g}</g>'
def fil(n,top):
    a,b=330,770;x=a+(b-a)*(n-1)/(len(F)-1);y=top+31
    return f'<svg style="position:absolute;left:0;top:0;overflow:visible" width="1080" height="200"><path d="M{x+100:.0f} {y}H886" stroke="{CR}" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round" opacity=".55"/>'+(f'<path d="M{a-6} {y}H{x-6:.0f}" stroke="{K}" stroke-width="4" stroke-linecap="round"/>' if n>1 else '')+liner(x,y-16,92,K)+ville(900,y+19,CR)+'</svg>'
def m(x,y,t,z=32,c=CR,al='c',w=700,lh=1.08):return tx(y,t,z,c,w,x,lh,'text-align:'+{'c':'center','l':'left','r':'right'}[al]+';transform:translateX('+{'c':'-50%','l':'0','r':'-100%'}[al]+')')
sv=lambda H,v:f'<svg style="position:absolute;left:0;top:0" width="1080" height="{H}">{v}</svg>'
FA='Martin Falbisoner, CC BY-SA 4.0';AK='AK-Bino, CC BY-SA 4.0'
def s1(H):
    o,ty,fin,bas=cadre(H,'','Ajaccio reçoit 2,5 fois plus<br>de croisiéristes qu’en 2005<br>'+C('Quel effet sur l’air ?'),79,'421 917 passagers ont fait escale à Ajaccio<br>de janvier à novembre 2026, contre environ<br>164 000 sur toute l’année 2005.',45,'Sources : CCI de Corse. Chiffre de 2005 lu sur un graphique, à 2 000 passagers près.<br>L’AIDAcosma à Ajaccio, octobre 2026, '+FA+', Wikimedia Commons, recadrée. Ce navire fonctionne au gaz naturel liquéfié.')
    return FONDI+tirage(crop('o2.jpg',.505,.5,.84,1.9),540,(fin+bas)/2+14,985,-1.6,1,(.5,0,200,-3))+o
def s2(H):
    o,ty,fin,bas=cadre(H,'D’abord, les bateaux ont grandi','Une escale amène presque<br>'+C('2 fois plus de monde'),80,'En moyenne, un bateau amène '+C('2 000 passagers')+'<br>en 2026, contre environ 1 050 vers 2004.<br>L’AIDAcosma peut en transporter 6 600.',45,'Sources : CCI de Corse, Le Moniteur, Agence du tourisme de la Corse, moyennes calculées par Capiscu. 2026 de janvier à novembre.<br>Photos prises à Ajaccio, AIDAman96, CC BY-SA 3.0, et '+AK+', Wikimedia Commons, recadrées.')
    k=(bas-fin)/690;mm=(fin+bas)/2+10
    return FONDI+tirage(crop('o0.jpg',.6,.53,.68,1.6),310,mm-165*k,int(440*k),-3,2,(.45,0,150,-4),'AIDAvita, 203 m','2011',1)+tirage(crop('o6.jpg',.51,.44,.93,1.62),672,mm+133*k,int(590*k),2,3,(.68,0,170,3),'AIDAcosma, 337 m','2022',1)+o
def s3(H):
    o,ty,fin,bas=cadre(H,'Et le port s’est adapté','Avec le môle croisière,<br>'+C('le trafic a presque doublé<br>en 2 ans'),82,'Mis en service fin 2008, il accueille maintenant<br>des navires de '+C('plus de 330 m')+'. L’année 2026<br>dépasse déjà 2025 de plus de 85 000 passagers.',44,'Sources : CCI de Corse, Agence du tourisme de la Corse, Insee. Valeurs de 2005 à 2008, de 2012 à 2015 et de 2020 à 2022 lues sur un graphique,<br>à 2 000 passagers près. 2026 de janvier à novembre.')
    Y=[y for y in range(2005,2027)];x0,x1=72,1008;p=(x1-x0)/len(Y);yb=bas-86;yt=fin+118;h=lambda v:(yb-yt)*v/502178;v=''
    X=lambda y:x0+(y-2005+.5)*p
    for y in Y:v+=f'<rect x="{X(y)-p*.39:.1f}" y="{yb-h(P[y]):.1f}" width="{p*.78:.1f}" height="{h(P[y]):.1f}" rx="4" fill="{CR if y<2009 else K}" opacity="{1 if y!=2026 else 1}"/>'
    v+=f'<path d="M{x0} {yb+1}H{x1}" stroke="{CR}" stroke-width="2.5" opacity=".6"/>'
    xm=X(2009)-p*.5;v+=f'<path d="M{xm:.0f} {yt+10:.0f}V{yb}" stroke="{CR}" stroke-width="3" stroke-dasharray="4 9" opacity=".7"/>'
    lb=m(xm-14,yt+4,'Ouverture<br>du môle',30,CR,'r',700)
    for y,t in((2009,'230 000'),(2005,'164 000')):lb+=f'<div class="t" style="position:absolute;left:{X(y):.0f}px;top:{yb-h(P[y])/2:.0f}px;font-size:29px;font-weight:800;line-height:1;color:#0C3B42;white-space:nowrap;transform:translate(-50%,-50%) rotate(-90deg)">{t}</div>'
    lb+=m(X(2011),yb-h(P[2011])-44,'450 000',32,CR,'c',800)+m(X(2016),yb-h(P[2016])-48,'502 000, record',34,CR,'c',800)+m(1010,yb-h(P[2026])-46,'422 000',34,CR,'r',800)
    lb+=m((X(2020)+X(2021))/2,yb-h(25000)-48,'Covid',26,CR,'c',700)
    for y in(2005,2009,2011,2016,2020,2026):lb+=m(X(y) if y!=2026 else 1010,yb+12,str(y),30,CR,'c' if y!=2026 else 'r',700)
    return FONDI+sv(H,v)+lb+o
def s4(H):
    o,ty,fin,bas=cadre(H,'Ces escales font aussi vivre du monde','Les croisières soutiennent<br>'+C('environ 240 emplois'),84,'C’est l’estimation pour 2023. Un croisiériste<br>dépense environ '+C('32 €')+' en ville, sans compter<br>les excursions.',46,'Source : étude commandée par la CCI de Corse, qui gère le port, avril à novembre 2023.<br>L’AIDAcosma à Ajaccio, mai 2022, '+AK+', Wikimedia Commons, recadrée.')
    return FONDI+tirage(crop('o8.jpg',.5,.66,.99,1.55),540,(fin+bas)/2+12,900,1.8,4,(.5,0,200,3))+o
def s5(H):
    o,ty,fin,bas=cadre(H,'Et la qualité de l’air ?','L’air du port est plus chargé<br>'+C('que celui du centre-ville'),80,'Le dioxyde d’azote irrite les poumons. En ville,<br>il vient d’abord des voitures. Les mesures<br>'+C('ne séparent pas ferries et croisières')+'.',45,'Source : Qualitair Corse, moyennes d’août à décembre 2023, en microgrammes par m³, parking Marconajo et station Canetto. Un autre point<br>de mesure du port, temporaire, a donné 23. Les limites sont fixées en moyenne sur une année. Directive européenne 2024/2881.')
    x0=72;L=936/42;h=min(168,(bas-fin)*.215);y0=fin+186;g=h+86;v=lb=''
    for i,(n,a,t,c) in enumerate((('Centre-ville',15,'environ 15',CR),('Port',19.6,'19,6',K))):
        y=y0+i*g;lb+=tx(y-50,n,38,CR,700);v+=f'<rect x="{x0}" y="{y:.0f}" width="{a*L:.0f}" height="{h:.0f}" rx="8" fill="{c}"/>'
        lb+=tx(y+h/2-34,t,60,'#0C3B42',800,x0+22,1.12,'text-shadow:none')
    yb=y0+g+h+22;lb+=tx(fin+50,'Dioxyde d’azote<br>dans l’air',30,CR,600,72,1.12)
    for q,t in((20,'Limite<br>en 2030'),(40,'Limite<br>actuelle')):
        X=x0+q*L;v+=f'<path d="M{X:.0f} {fin+118:.0f}V{yb:.0f}" stroke="{CR}" stroke-width="4" stroke-dasharray="4 10" stroke-linecap="round"/>';lb+=m(X,fin+44,t,30,CR,'c',700)+m(X,yb+8,str(q),36,CR,'c',800)
    return FONDI+sv(H,v)+lb+o
PUF='M24 60A20 20 0 0 1 22 20A24 24 0 0 1 66 14A22 22 0 0 1 80 60Z'
def puf(x,y,w,c):return f'<path transform="translate({x:.0f} {y:.0f}) scale({w/100:.3f})" fill="{c}" d="{PUF}"/>'
def s6(H):
    o,ty,fin,bas=cadre(H,'Au départ de 2 paquebots,','un collectif a relevé<br>'+C('jusqu’à 60 fois plus<br>de particules très fines'),80,'C’est un pic, mesuré un seul après-midi près<br>du port, en octobre 2023. Il n’existe pas encore<br>de limite pour ces particules.',45,'Source : collectif Terra, 1er octobre 2023, place Abbatucci, 321 000 particules par cm³ au maximum, contre moins de 5 000 habituellement en ville.<br>Selon Qualitair Corse, le passage d’une fumée dure en général moins d’une heure.')
    n=10;g=936/n;w=g*.86;a=fin+30;v=puf(72,a+4,w,CR);lb=tx(a+6,'Niveau habituel en ville',38,CR,700,72+g+8)
    y=a+100;ph=(bas-y-80)/6;lb+=tx(y,'Au plus fort du pic',38,K,700)
    for i in range(60):v+=puf(72+i%n*g,y+62+i//n*min(ph,88),w,K)
    return FONDI+sv(H,v)+lb+o
GOU='M20 0C28 16 38 27 38 40A18 18 0 0 1 2 40C2 27 12 16 20 0Z'
def gou(x,y,w,c):return f'<path transform="translate({x:.0f} {y:.0f}) scale({w/40:.3f})" fill="{c}" d="{GOU}"/>'
def s7(H):
    o,ty,fin,bas=cadre(H,'En parallèle, les règles se durcissent','Les carburants contiennent<br>'+C('beaucoup moins de soufre'),80,'À Ajaccio, le '+C('dioxyde d’azote a baissé<br>d’environ un tiers')+' en 10 ans. La part des<br>seules croisières n’est pas connue.',46,'Sources : Organisation maritime internationale, ministère de la Transition écologique, Qualitair Corse. Limites en mer. Avant 2020, une limite<br>européenne de 1,5 % visait les navires à passagers en service régulier. À quai, la limite est de 0,1 % depuis 2010.')
    n=12;g=936/n;w=g*.6;blk=(bas-fin-60)/3.35;v=lb='';y=fin+38
    for t,q,z,c in(('Limite mondiale avant 2020','3,5 %',35,CR),('Limite mondiale depuis 2020','0,5 %',5,CR),('En Méditerranée depuis mai 2025','0,1 %',1,K)):
        lb+=tx(y,t,38,CR,700)+tx(y-8,q,54,c,800,1008,1.05,'transform:translateX(-100%)')
        for i in range(z):v+=gou(72+i%n*g,y+62+i//n*(w*1.62),w,c)
        y+=62+-(-z//n)*w*1.62+40
    return FONDI+sv(H,v)+lb+o
def s8(H):
    o,ty,fin,bas=cadre(H,'Et demain ?','En Europe, les paquebots<br>devront '+C('se brancher à quai<br>à partir de 2030'),80,'Le courant remplacera leurs moteurs à l’arrêt.<br>Une exception existe pour les '+C('îles non reliées<br>au réseau du continent')+'. Le cas d’Ajaccio<br>reste à préciser.',43,'Sources : règlements européens FuelEU Maritime, 2023/1805, et 2023/1804, article 9. Une autre solution sans émission est aussi acceptée.<br>L’AIDAcosma à Ajaccio, mai 2022, '+AK+', Wikimedia Commons, recadrée.')
    return FONDI+tirage(crop('o4.jpg',.5,.6,.86,1.5),540,(fin+bas)/2+12,720 if H>1400 else 620,-2,5,(.5,0,190,-3))+o
F=[s1,s2,s3,s4,s5,s6,s7,s8]
if __name__=='__main__':
    with sync_playwright() as p:
        br=p.chromium.launch();pg=br.new_page(viewport={'width':1080,'height':1440},device_scale_factor=2)
        def cap(f):
            pg.screenshot(path='/tmp/te/x.png');cv2.imwrite(f,cv2.resize(cv2.imread('/tmp/te/x.png'),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),[1,95])
        for i,f in enumerate(F,1):
            IDX=i;pg.set_content(doc(N,W,FT+f(1440)).replace('height:1350px','height:1440px'));pg.evaluate('document.fonts.ready');pg.wait_for_timeout(200)
            r=pg.evaluate("[...document.querySelectorAll('.t')].map(e=>[e.textContent.slice(0,22),Math.round(e.getBoundingClientRect().left),Math.round(e.getBoundingClientRect().right)]).filter(x=>x[2]>1030||x[1]<40)")
            if r:print(i,'LARGE',r)
            cap(O+f'croisieres-instagram-{i}.jpg')
        IDX=0;pg.set_viewport_size({'width':1080,'height':1350})
        for n,f in(('',s1),('-2',s5)):
            pg.set_content(doc(N,W,FT+f(1350)));pg.evaluate('document.fonts.ready');pg.wait_for_timeout(200);cap(O+f'croisieres-facebook{n}.jpg')
        br.close()
    A=np.full((1460,2190,3),255,np.uint8)
    for i in range(8):A[(i//4)*730:(i//4)*730+720,(i%4)*548:(i%4)*548+540]=cv2.resize(cv2.imread(O+f'croisieres-instagram-{i+1}.jpg'),(540,720),interpolation=cv2.INTER_AREA)
    cv2.imwrite('/tmp/te/cc.png',A)
