# Zone pilote d'Ajaccio : chaque bâtiment actuel était-il déjà là en 1951, 1975, 1982 et 2002 ?
# Le modèle apprend sur les bâtiments datés par le cadastre, et il est jugé sur des quartiers jamais vus.
import json,struct,math,io,os,urllib.request,urllib.parse,time,concurrent.futures as cf,numpy as np,collections
import cv2,torch,torch.nn as nn
torch.set_num_threads(os.cpu_count());torch.manual_seed(1);np.random.seed(1)
D='res/temps/';S0,W0,N0,E0=41.85,8.58,41.995,8.87
C=20037508.342789244;TW=2*C/4096;Z=17
def merc(la,lo):return lo*C/180,math.log(math.tan(math.pi/4+math.radians(la)/2))*C/math.pi
PX=2*C/(2**Z*256);xa,ya=merc(N0,W0);xb,yb=merc(S0,E0)
tx0,ty0=int((xa+C)/(256*PX)),int((C-ya)/(256*PX));tx1,ty1=int((xb+C)/(256*PX)),int((C-yb)/(256*PX))
# bâtiments
B=[]
for t in json.load(open(D+'bati/index.json')):
    a,b=map(int,t.split('-'));X0,Y0=a*TW-C,C-b*TW
    if X0>xb or X0+TW<xa or Y0<yb or Y0-TW>ya:continue
    d=open(D+f'bati/{t}.bin','rb').read();p=0;i=0
    while p<len(d):
        y,u,ar,n,_,_,x,yy=struct.unpack_from('<BBHBhhHH',d,p);p+=13;pt=[(x,yy)]
        for k in range(n-1):
            dx,dy=struct.unpack_from('<hh',d,p);p+=4;x+=dx;yy+=dy;pt.append((x,yy))
        P=np.array(pt,float)/65535*TW;P=np.stack([(X0+P[:,0]+C)/PX-tx0*256,(C-(Y0-P[:,1]))/PX-ty0*256],1)
        c=P.mean(0)
        if 80<c[0]<(tx1-tx0+1)*256-80 and 80<c[1]<(ty1-ty0+1)*256-80:B.append((t,i,y+1799 if y else 0,ar,u,P))
        i+=1
Y=np.array([b[2] for b in B]);print('bâtiments pilote',len(B),'datés',int((Y>0).sum()),'surface datée',round(sum(b[3] for b in B if b[2])/sum(b[3] for b in B),3))
CEN=np.array([b[5].mean(0) for b in B]);need=set()
for x,y in CEN:
    for a in(-90,90):
        for b in(-90,90):need.add((int((x+a)//256),int((y+b)//256)))
print('tuiles par époque',len(need))
E={1951:('ORTHOIMAGERY.ORTHOPHOTOS.1950-1965','BDORTHOHISTORIQUE','image/png'),1975:('ORTHOIMAGERY.ORTHOPHOTOS.1965-1980','BDORTHOHISTORIQUE','image/png'),1982:('ORTHOIMAGERY.ORTHOPHOTOS.1980-1995','BDORTHOHISTORIQUE','image/png'),2002:('ORTHOIMAGERY.ORTHOPHOTOS2002','normal','image/jpeg')}
def tu(l,x,y):
    u=f'https://data.geopf.fr/wmts?SERVICE=WMTS&VERSION=1.0.0&REQUEST=GetTile&LAYER={l[0]}&STYLE={l[1]}&FORMAT={l[2]}&TILEMATRIXSET=PM&TILEMATRIX={Z}&TILEROW={ty0+y}&TILECOL={tx0+x}'
    for k in range(4):
        try:return cv2.imdecode(np.frombuffer(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'capiscu.fr'}),timeout=60).read(),np.uint8),cv2.IMREAD_GRAYSCALE)
        except Exception as e:err=e;time.sleep(2*(k+1))
    return None
T=48;PATCH={}
def patch(M,P):
    c=(P.min(0)+P.max(0))/2;h=min(90,max(24,(P.max(0)-P.min(0)).max()*.85));f=T/(2*h)
    A=np.array([[f,0,T/2-f*c[0]],[0,f,T/2-f*c[1]]],np.float32);g=cv2.warpAffine(M,A,(T,T),flags=cv2.INTER_AREA if f<1 else cv2.INTER_LINEAR)
    m=np.zeros((T,T),np.uint8);cv2.fillPoly(m,[np.round((P-c)*f+T/2).astype(np.int32)],255);return g,m
MK=None;H=(ty1-ty0+1)*256;WW=(tx1-tx0+1)*256;print('mosaïque',WW,H)
for e,l in E.items():
    t0=time.time();M=np.zeros((H,WW),np.uint8);q=sorted(need);ko=0
    with cf.ThreadPoolExecutor(24) as ex:
        for (x,y),im in zip(q,ex.map(lambda k:tu(l,*k),q)):
            if im is None or not(0<=x*256<WW and 0<=y*256<H):ko+=1;continue
            M[y*256:y*256+256,x*256:x*256+256]=im
    G=np.zeros((len(B),T,T),np.uint8);Q=np.zeros((len(B),T,T),np.uint8)
    for k,b in enumerate(B):G[k],Q[k]=patch(M,b[5])
    PATCH[e]=G;MK=Q;print(e,'tuiles manquantes',ko,round(time.time()-t0),'s',flush=True)
del M
def prep(G,Q):
    g=G.astype(np.float32);m=g.mean((1,2),keepdims=True);s=g.std((1,2),keepdims=True)+8
    return torch.from_numpy(np.stack([(g-m)/s,Q.astype(np.float32)/127.5-1],1))
XX={e:prep(PATCH[e],MK) for e in E}
class R(nn.Module):
    def __init__(s):
        super().__init__();c=lambda a,b:nn.Sequential(nn.Conv2d(a,b,3,padding=1,bias=False),nn.BatchNorm2d(b),nn.ReLU(),nn.Conv2d(b,b,3,padding=1,bias=False),nn.BatchNorm2d(b),nn.ReLU(),nn.MaxPool2d(2))
        s.f=nn.Sequential(nn.Conv2d(2,32,5,stride=2,padding=2,bias=False),nn.BatchNorm2d(32),nn.ReLU(),c(32,64),c(64,96),nn.AdaptiveAvgPool2d(1),nn.Flatten(),nn.Dropout(.3));s.h=nn.Linear(96+4,1)
    def forward(s,x,e):return s.h(torch.cat([s.f(x),nn.functional.one_hot(e,4).float()],1))[:,0]
bloc=((CEN[:,0]*PX/1.34//900).astype(int)*7919+(CEN[:,1]*PX/1.34//900).astype(int)*104729);ub=np.unique(bloc);np.random.shuffle(ub);fold=np.searchsorted(np.sort(ub),bloc);perm=np.random.permutation(len(ub));fold=perm[fold]%5
L=list(E);tr=[]
for ei,e in enumerate(L):
    for k in np.where((Y>0)&((Y<=e-1)|(Y>=e+2)))[0]:tr.append((k,ei,int(Y[k]<=e-1)))
tr=np.array(tr);print('exemples',len(tr),{L[i]:(int((tr[:,1]==i).sum()),round(tr[tr[:,1]==i,2].mean(),3)) for i in range(4)},flush=True)
oof=np.zeros((len(B),4),np.float32)
def aug(x):
    k=np.random.randint(8)
    if k&1:x=x.flip(3)
    if k&2:x=x.flip(2)
    if k&4:x=x.transpose(2,3)
    g=x[:,:1]*(1+.25*torch.randn(len(x),1,1,1))+.2*torch.randn(len(x),1,1,1);dx,dy=np.random.randint(-3,4,2)
    return torch.cat([torch.roll(g,(int(dx),int(dy)),(2,3)),x[:,1:]],1)
def entraine(sel,ep=9):
    n=R();o=torch.optim.AdamW(n.parameters(),2e-3,weight_decay=1e-3);S=torch.optim.lr_scheduler.OneCycleLR(o,4e-3,total_steps=ep*(len(sel)//256+1));l=nn.BCEWithLogitsLoss(reduction='none')
    # chaque époque pèse autant, et présents et absents aussi
    w=np.zeros(len(sel),np.float32)
    for ei in range(4):
        for v in(0,1):
            q=(sel[:,1]==ei)&(sel[:,2]==v);w[q]=len(sel)/8/max(1,q.sum())
    w=np.clip(w,0,6)
    for _ in range(ep):
        n.train();p=np.random.permutation(len(sel))
        for i in range(0,len(p),256):
            j=p[i:i+256];s=sel[j];x=torch.stack([XX[L[b]][a] for a,b in s[:,:2]]);o.zero_grad();(l(n(aug(x),torch.from_numpy(s[:,1])),torch.from_numpy(s[:,2]).float()*.96+.02)*torch.from_numpy(w[j])).mean().backward();o.step();S.step()
    n.eval();return n
for f in range(5):
    t0=time.time();n=entraine(tr[fold[tr[:,0]]!=f]);k=np.where(fold==f)[0]
    with torch.no_grad():
        for ei,e in enumerate(L):
            for i in range(0,len(k),1024):oof[k[i:i+1024],ei]=torch.sigmoid(n(XX[e][k[i:i+1024]],torch.full((len(k[i:i+1024]),),ei))).numpy()
    print('pli',f,round(time.time()-t0),'s',flush=True)
A=np.array([b[3] for b in B],float);R_={}
for ei,e in enumerate(L):
    q=(Y>0)&((Y<=e-1)|(Y>=e+2));t=Y[q]<=e-1;p=oof[q,ei]
    # seuil qui donne la bonne surface totale
    th=np.linspace(.05,.95,181);b=th[np.argmin([abs((A[q]*(p>x)).sum()-(A[q]*t).sum()) for x in th])]
    o=p>b;r=np.argsort(np.argsort(p));auc=(r[t].sum()-t.sum()*(t.sum()-1)/2)/(t.sum()*(~t).sum())
    R_[e]=dict(n=int(q.sum()),seuil=float(b),juste=float((o==t).mean()),rappel=float(o[t].mean()),precision=float(t[o].mean()),faux=float(o[~t].mean()),auc=float(auc),surface_vraie=float((A[q]*t).sum()),surface_predite=float((A[q]*o).sum()));print(e,R_[e])
np.savez_compressed(D+'pilote.npz',p=(oof*255).round().astype(np.uint8),t=np.array([b[0] for b in B]),i=np.array([b[1] for b in B]),y=Y,a=A,u=np.array([b[4] for b in B]),fold=fold)
json.dump(R_,open(D+'qualite.json','w'))
# extraits pour vérifier à l'œil
for ei,e in enumerate(L):
    q=np.where(Y==0)[0];rows=[]
    for lo,hi in((.95,1),(.6,.8),(.2,.4),(0,.05)):
        k=q[(oof[q,ei]>=lo)&(oof[q,ei]<=hi)];k=k[A[k]>60];k=np.random.permutation(k)[:14];im=[cv2.resize(cv2.drawContours(cv2.cvtColor(PATCH[e][z],cv2.COLOR_GRAY2BGR),cv2.findContours(MK[z],cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],-1,(80,90,255),1),(110,110),interpolation=cv2.INTER_NEAREST) for z in k];im+= [np.zeros((110,110,3),np.uint8)]*(14-len(im));rows.append(np.hstack(im))
    cv2.imwrite(D+f'extraits-{e}.jpg',np.vstack(rows))
# dates des clichés de 1951 et données Cerema
def get(u):return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'capiscu.fr'}),timeout=300).read()
try:
    j=json.loads(get("https://data.geopf.fr/wfs/ows?SERVICE=WFS&VERSION=2.0.0&REQUEST=GetFeature&OUTPUTFORMAT=application/json&TYPENAMES=pva:image&COUNT=5000&CQL_FILTER="+urllib.parse.quote("dataset_identifier='4149-0011'")));print('clichés 1951',j.get('numberMatched'),collections.Counter(f['properties']['date_cliche'][:10] for f in j['features']));json.dump([[f['properties']['date_cliche'][:10],f['properties']['x'],f['properties']['y']] for f in j['features']],open(D+'cliches1951.json','w'))
except Exception as e:print('clichés',e)
try:
    import csv
    d=json.loads(get('https://www.data.gouv.fr/api/1/datasets/consommation-despaces-naturels-agricoles-et-forestiers-du-1er-janvier-2011-au-1er-janvier-2025/'));u=[r['url'] for r in d['resources'] if r['format']=='csv' and 'com' in r['title']][0];b=get(u)
    try:t=b.decode('utf8')
    except:t=b.decode('latin1')
    r=csv.DictReader(io.StringIO(t),delimiter=';' if t[:3000].count(';')>t[:3000].count(',') else ',');X=[x for x in r if any(str(v)[:2] in('2A','2B') and len(str(v))==5 for v in list(x.values())[:3])];print('cerema',u,len(X),r.fieldnames[:60]);json.dump(X,open(D+'cerema.json','w'),ensure_ascii=False);print({k:v for k,v in next(x for x in X if '2A004' in x.values()).items()})
except Exception as e:print('cerema',e)
