import pandas as pd,numpy as np,json,gzip
from sklearn.linear_model import Ridge
from sklearn.ensemble import HistGradientBoostingRegressor as H
from sklearn.model_selection import GroupKFold
D=pd.read_pickle('D.pkl').reset_index(drop=True);R=json.load(open('res/relief.json'));S=json.load(gzip.open('res/s.json.gz'))['S']
nid={s['nom']+str(s['al']):i for i,s in S.items()};D['id']=[nid[a+str(int(b) if float(b).is_integer() else b)] for a,b in zip(D.st,D.al)]
def rel(z):
    z=np.array(z,float);r=[z[1+8*k:9+8*k] for k in range(4)];o=[]
    for k in(1,2,3): o+=[(z[0]-r[k].mean())/100]
    o+=[(z[0]-min(r[1].min(),r[2].min()))/100,(max(r[2].max(),r[3].max())-z[0])/500,(r[0].max()-r[0].min())/100]
    return o
F=['p1','p2','p5','fond','crete','pente'];RS={i:rel(R['s'+i]) for i in S}
for k,n in enumerate(F): D[n]=D.id.map(lambda i:RS[i][k])
T3=['meteofrance_seamless1','italia_meteo_arpae_icon_2i1','icon_seamless1','ecmwf_ifs1'];D=D.dropna(subset=T3).reset_index(drop=True)
D['moy']=D[T3[:3]].mean(axis=1);D['clair']=1-D.nua/100;D['calme']=np.exp(-D.ven/8);D['l']=np.where((D.h>=20)|(D.h<=8),'nuit',np.where((D.h>=11)&(D.h<=17),'jour','autre'))
D['y']=D.o-D.moy
def X(d):
    c=[d[m]-d.moy for m in(T3[0],T3[1],T3[3])];b=(d.clair*d.calme);o=c+[d.clair,d.calme,b,d.al/1000]
    for n in F:o+=[np.tanh(d[n]/2),np.tanh(d[n]/2)*b]
    o+=[np.tanh(d.fond/1.0)*c[0],np.exp(-d.fond.clip(0)/.4),np.exp(-d.fond.clip(0)/.4)*b]
    return np.column_stack(o)
f=lambda e:f'{e.mean():+.1f} moy {e.abs().mean():.2f}  >3°: {100*(e.abs()>3).mean():.0f}%  >5°: {100*(e.abs()>5).mean():.1f}%'
D['lin']=0.;D['gbm']=0.

from sklearn.model_selection import GroupKFold
D['bl']=pd.cut(D.t.astype('int64'),3,labels=False);G=X(D);y=D.y.to_numpy();hh=D.h.to_numpy();p=np.zeros(len(D))
W=np.array([1,.7,.35]);dh=lambda h:np.minimum((hh-h)%24,(h-hh)%24)
for _,te0 in GroupKFold(8).split(D,groups=D.id):
    te_=np.zeros(len(D),bool);te_[te0]=True
    for b in range(3):
        te=te_&(D.bl==b).to_numpy();tr=~te_&(D.bl!=b).to_numpy()
        for h in range(24):
            e=dh(h);q=tr&(e<3);z=te&(hh==h);p[z]=Ridge(30).fit(G[q],y[q],sample_weight=W[e[q]]).predict(G[z])
D['Ph']=D.moy+p
for l in('nuit','jour','autre'):
    x=D[D.l==l];print(l,'heure par heure',f(x.Ph-x.o))
print('minimum de la nuit');n=D[(D.h<=9)].groupby(['id',D.t.dt.date])
u=n[['o','Ph',T3[0]]].min();print('  actuel',f(u[T3[0]]-u.o),'| corrigé',f(u.Ph-u.o))
n=D[(D.h>=11)&(D.h<=18)].groupby(['id',D.t.dt.date]);u=n[['o','Ph',T3[0]]].max();print('maximum du jour\n  actuel',f(u[T3[0]]-u.o),'| corrigé',f(u.Ph-u.o))
co=[]
for h in range(24):
    e=dh(h);q=e<3;r=Ridge(30).fit(G[q],y[q],sample_weight=W[e[q]]);co.append([round(float(r.intercept_),4)]+[round(float(c),4) for c in r.coef_])
# écart propre à chaque station, nuit et jour
D['r']=D.o-D.Ph;st=[]
for i,g in D.groupby('id'):
    a=[round(float(g[g.l==l].r.sum()/(len(g[g.l==l])+60)),2) for l in('nuit','jour','autre')];st.append([S[i]['nom'],S[i]['la'],S[i]['lo'],S[i]['al'],*a])
Z={c:[z[0]]+[round(v,3) for v in rel(z)] for k,z in R.items() if k[0]=='c' for c in[k[1:]]}
json.dump({'co':co,'st':st,'z':Z},open('correction.json','w'),separators=(',',':'))
import os;print(os.path.getsize('correction.json'))
