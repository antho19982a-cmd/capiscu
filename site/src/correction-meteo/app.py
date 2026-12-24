import json,gzip,numpy as np
C=json.load(open('correction.json'));N=json.load(gzip.open('res/noel.json.gz'));pos={c[0]:c for c in json.load(open('communes.json'))}
M=['meteofrance_seamless','italia_meteo_arpae_icon_2i','icon_seamless','ecmwf_ifs']
def corr(n,k):
    h=N[n]['h'];v=[h['temperature_2m_'+m][k] for m in M];c=(h['cloud_cover_'+M[0]][k]or 0);w=h['wind_speed_10m_'+M[0]][k]
    if any(x is None for x in v) or w is None:return None
    y=np.mean(v[:3]);z=C['z'][n];cl=1-c/100;ca=np.exp(-w/8);b=cl*ca;d0=v[0]-y
    x=[d0,v[1]-y,v[3]-y,cl,ca,b,N[n]['e']/1000]
    for q in z[1:]:x+=[np.tanh(q/2),np.tanh(q/2)*b]
    f=max(z[4],0);x+=[np.tanh(z[4])*d0,np.exp(-f/.4),np.exp(-f/.4)*b]
    hh=k%24;r=C['co'][hh];o=y+r[0]+np.dot(r[1:],x)
    P=pos[n];best=None
    for s in C['st']:
        d=np.hypot((s[1]-P[1])*111.2,(s[2]-P[2])*82.3)
        if d<5 and abs(s[3]-N[n]['e'])<100:
            g=np.exp(-(d/3)**2-(abs(s[3]-N[n]['e'])/70)**2)
            if best is None or g>best[0]:best=(g,s)
    if best:o+=best[0]*best[1][4 if hh>=20 or hh<=8 else 5 if 11<=hh<=17 else 6]
    return o
if __name__=='__main__':
    for n in('corte','ajaccio','figari','propriano','bastia','calvi','porto-vecchio','zicavo','sartene','ponte-leccia','omessa','calacuccia','levie'):
        if n not in N:print('absent',n);continue
        a=N[n]['h']['temperature_2m_'+M[0]];print(n.ljust(14),N[n]['e'],C['z'][n][:5],'| 21h jeu, 4h 8h 15h ven : avant',[round(a[k]) for k in(21,28,32,39)],'après',[round(float(corr(n,k))) for k in(21,28,32,39)],[round(N[n]['h']['temperature_2m_'+m][32],1) for m in M])
    X=[corr(n,32)-N[n]['h']['temperature_2m_'+M[0]][32] for n in N];print('écart à 8 h : min %.1f max %.1f médiane %.1f'%(min(X),max(X),np.median(X)))
    X=[corr(n,k) is None for n in N for k in range(72)];print('trous',sum(X))
    # Corte vu depuis sa station Météo-France
    import re;src=open('mod2.py').read();ns={'np':np};exec(src[src.index('def rel'):src.index("F=[")],ns)
    S=json.load(gzip.open('res/s.json.gz'))['S'];R=json.load(open('res/relief.json'))
    for n,st in(('corte','CORTE'),):
        i=next(k for k,s in S.items() if s['nom']==st);C['z'][n]=[R['s'+i][0]]+ns['rel'](R['s'+i]);e=N[n]['e'];N[n]['e']=S[i]['al'];pos[n]=[n,S[i]['la'],S[i]['lo']]
        for m in M:N[n]['h']['temperature_2m_'+m]=[x+.0065*(e-S[i]['al']) for x in N[n]['h']['temperature_2m_'+m]]
        v=[float(corr(n,k)) for k in range(72)];print(n,'station : 21h,4h,8h,15h',[round(v[k]) for k in(21,28,32,39)],'min/max vendredi',round(min(v[24:48])),round(max(v[24:48])))
        print('mesures cette semaine, minimum par jour',{d:min(t for k,t in S[i]['o'].items() if k[:8]==d) for d in('20261220','20261221','20261222','20261223')})
