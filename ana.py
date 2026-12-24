import json,gzip,numpy as np,pandas as pd
J=json.load(gzip.open('res/s.json.gz'));S,P=J['S'],J['P']
R=[]
for i,s in S.items():
    b=P['best_match'][i]['time'];d={'t':b}
    for m in P: 
        h=P[m][i];assert h['time']==b
        for a,k in(('0','temperature_2m'),('1','temperature_2m_previous_day1')): d[m+a]=np.array(h[k],float)
    h=P['meteofrance_seamless'][i];d['nua']=h['cloud_cover'];d['ven']=h['wind_speed_10m']
    x=pd.DataFrame(d);x['o']=[s['o'].get(t[:13].replace('-','').replace('T','')) for t in b];x['st']=s['nom'];x['al']=s['al'];R.append(x)
D=pd.concat(R).dropna(subset=['o']);D['t']=pd.to_datetime(D.t);D['h']=(D.t.dt.hour+1)%24
D.to_pickle('D.pkl');N=D[(D.h>=20)|(D.h<=8)];Z=D[(D.h>=11)&(D.h<=17)]
print(len(D),D.t.min(),D.t.max())
print('prévision de la veille : biais / erreur moyenne absolue / part à plus de 3°')
f=lambda e:f'{e.mean():+.1f} {e.abs().mean():.1f} {100*(e.abs()>3).mean():.0f}%'
for m in P: print(f'{m:32}','NUIT',f(N[m+'1']-N.o),' JOUR',f(Z[m+'1']-Z.o),'| du jour NUIT',f(N[m+'0']-N.o))
print(N.groupby('st').apply(lambda x:pd.Series({'al':x.al.iloc[0],**{m[:18]:(x[m+'1']-x.o).mean() for m in('meteofrance_seamless','ecmwf_ifs','icon_seamless','italia_meteo_arpae_icon_2i')}}),include_groups=False).round(1).to_string())
