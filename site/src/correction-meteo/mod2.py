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
# jamais entraîné ni sur la station testée, ni sur la période testée
D['bl']=pd.cut(D.t.astype('int64'),3,labels=False)
G=X(D);FG=D[['h','al','clair','calme','ven','nua']+F].assign(a=D[T3[0]]-D.moy,b=D[T3[1]]-D.moy,c=D[T3[3]]-D.moy,m=D.moy).to_numpy()
for tr0,te0 in GroupKFold(8).split(D,groups=D.id):
    te_=np.zeros(len(D),bool);te_[te0]=True
    for b in range(3):
        te=te_&(D.bl==b).to_numpy();tr=~te_&(D.bl!=b).to_numpy()
        for l in('nuit','jour','autre'):
            q=(D.l==l).to_numpy();D.loc[te&q,'lin']=Ridge(30).fit(G[tr&q],D.y[tr&q]).predict(G[te&q])
        D.loc[te,'gbm']=H(max_iter=120,learning_rate=.05,max_leaf_nodes=8,min_samples_leaf=800,l2_regularization=10).fit(FG[tr],D.y[tr]).predict(FG[te])
D['Plin']=D.moy+D.lin;D['Pgbm']=D.moy+D.gbm;D.to_pickle('D2.pkl')
for l in('nuit','jour','autre'):
    x=D[D.l==l];print(l);[print('  ',n.ljust(24),f(x[n]-x.o)) for n in(T3[0],'moy','Plin','Pgbm')]
x=D[(D.l=='nuit')&(D.clair>.7)&(D.ven<8)];print('nuits claires et calmes',len(x));[print('  ',n.ljust(24),f(x[n]-x.o)) for n in(T3[0],'moy','Plin','Pgbm')]
for s in('CORTE','AJACCIO','FIGARI','PROPRIANO','VIVARIO_SAPC','PIOGGIOLA','PERI_SAPC'):
    x=D[(D.l=='nuit')&(D.st==s)];print(s,'actuel',f(x[T3[0]]-x.o),'| lin',f(x.Plin-x.o),'| gbm',f(x.Pgbm-x.o))
