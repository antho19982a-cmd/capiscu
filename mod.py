import pandas as pd,numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor as H
from sklearn.model_selection import GroupKFold
D=pd.read_pickle('D.pkl');M=[c[:-1] for c in D if c.endswith('1') and c!='meteofrance_arome_france1']
D['moy']=D[[m+'1' for m in('meteofrance_seamless','italia_meteo_arpae_icon_2i','icon_seamless')]].mean(axis=1)
D['l']=np.where((D.h>=20)|(D.h<=8),'nuit',np.where((D.h>=11)&(D.h<=17),'jour','autre'))
f=lambda e:f'{e.mean():+.1f} {e.abs().mean():.2f} {100*(e.abs()>3).mean():.0f}% pire décile {e.abs().quantile(.9):.1f}'
for l in('nuit','jour'):
    x=D[D.l==l];print(l,'actuel',f(x['meteofrance_seamless1']-x.o),'| moyenne de 3 modèles',f(x.moy-x.o))
