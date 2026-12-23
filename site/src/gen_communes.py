# Fabrique communes.js (contours fins, recensements 1936-2025, surface, point central) et img/ombre.webp (relief)
import json,math,numpy as np,cv2
from shapely.geometry import shape,Polygon,MultiPolygon
from shapely.ops import polylabel,unary_union
v_=open('/home/claude/flash/demain/v.py').read(); exec(v_[:v_.index('# 1 avalanche')])   # DEM, cote, ex()
ST='/home/claude/site/'; g=json.load(open('/home/claude/villages/communes.geojson')); N=json.load(open('/home/claude/villages/data.json')); D=json.load(open('/home/claude/evolution/src/pop.json')); H=D['h']
CH=[('PTOT36',1936),('PTOT54',1954),('PSDC62',1962),('PSDC68',1968),('PSDC75',1975),('PSDC82',1982),('PSDC90',1990),('PSDC99',1999),('PMUN06',2006),('PMUN11',2011),('PMUN15',2015)]; AN_=[a for _,a in CH]+[2019,2025]
par={x[2]:(n,x[0],x[1]) for n,x in N.items()}
NOM={m[0]:m[2] for m in json.load(open(ST+'src/mairies.json'))}
F={f['properties']['code']:shape(f['geometry']) for f in g['features']}; assert len(F)==360==len(D['r'])
pj=lambda geo,f:[[ [f(x,y) for x,y in r.coords] for r in [p.exterior,*p.interiors]] for p in (geo.geoms if isinstance(geo,MultiPolygon) else [geo])]
P={c:pj(q,ex) for c,q in F.items()}; al=np.array([pt for q in P.values() for p in q for r in p for pt in r]); x0,y0=al.min(0); x1,y1=al.max(0); k=10000/(y1-y0); W,Ht=round((x1-x0)*k),10000
R=6371.0088
def km2(q):
    m=lambda lo,la:(math.radians(lo)*R*math.cos(math.radians(42.15)),R*math.radians(la)*1.0); t=0
    for p in (q.geoms if isinstance(q,MultiPolygon) else [q]):
        for s,r in [(1,p.exterior)]+[(-1,i) for i in p.interiors]:
            a=0; c=list(r.coords)
            for (l1,b1),(l2,b2) in zip(c,c[1:]): a+=math.radians(l2-l1)*(2+math.sin(math.radians(b1))+math.sin(math.radians(b2)))
            t+=s*abs(a*R*R/2)
    return t
out=[]; npt=0
for c in sorted(F,key=lambda c:NOM[c].replace('L’Î','I').replace('La Porta','Porta').replace('É','E').replace('Î','I').replace('È','E').replace('’',"'")):
    n,p25,p19=par[c]; n=NOM[c]; r=D['r'][c]; pop=[round(float(r[H.index(h)])) for h,_ in CH]+[p19,p25]; d=''; ps=[]
    for p in P[c]:
        for ring in p:
            q=[(round((x-x0)*k),round((y-y0)*k)) for x,y in ring]; z=[q[0]]
            for a in q[1:]:
                if a!=z[-1]: z.append(a)
            if z[-1]==z[0]: z.pop()
            if len(z)<3: continue
            npt+=len(z); d+=f'M{z[0][0]} {z[0][1]}l'+' '.join(f'{b[0]-a[0]} {b[1]-a[1]}' for a,b in zip(z,z[1:]))+'z'
        ps.append(Polygon([((x-x0)*k,(y-y0)*k) for x,y in p[0]]).buffer(0))
    big=max(ps,key=lambda s:s.area); big=max(big.geoms,key=lambda s:s.area) if isinstance(big,MultiPolygon) else big; ce=polylabel(big,20)
    out.append([n,pop,d.replace(' -','-'),[round(ce.x),round(ce.y)],round(km2(F[c]),1)])
T=[sum(o[1][i] for o in out) for i in range(len(AN_))]; print(AN_,T,'points',npt,'largeur',W); print({o[0]:o[4] for o in out if o[0] in('Ajaccio','Corte','Bastia','Sartène','Porto-Vecchio')},'total km2',round(sum(o[4] for o in out)))
open(ST+'communes.js','w',encoding='utf-8').write('// Une ligne par commune : nom, habitants (Insee), contour (IGN), point central, surface en km2\nconst VB="0 0 %d %d",ANS=%s;\nconst COMMUNES=[\n'%(W,Ht,json.dumps(AN_,separators=(',',':')))+',\n'.join(json.dumps(o,ensure_ascii=False,separators=(',',':')) for o in out)+'\n];\n')
# ---- ombre du relief, calée sur les contours
h=2400; s_=h/(y1-y0); w=round((x1-x0)*s_); m_=113.4/s_
z=cv2.GaussianBlur(np.float32(DEM),(0,0),1.1); z=cv2.warpAffine(z,np.float32([[s_/2,0,-x0*s_],[0,s_/2,-y0*s_]]),(w,h),flags=cv2.INTER_CUBIC); z=cv2.GaussianBlur(z,(0,0),.8)
gx=(np.roll(z,-1,1)-np.roll(z,1,1))/2/m_; gy=(np.roll(z,-1,0)-np.roll(z,1,0))/2/m_
sh=np.clip((1+(gx*.6+gy*.6)*1.15)/np.sqrt(1+gx*gx+gy*gy),.42,1.3)/1.3
im=np.clip(sh*255*1.12,0,255).astype(np.uint8); al_=np.zeros((h,w),np.uint8)
for q in P.values():
    for p in q: cv2.fillPoly(al_,[np.round((np.array(p[0])-np.array([x0,y0]))*s_*16).astype(np.int32)],255,cv2.LINE_AA,4)
mk=np.zeros((h,w),np.uint8); mk[1034:1058,808:908]=255; im=cv2.inpaint(im,mk,5,cv2.INPAINT_TELEA); im[al_==0]=255; cv2.imwrite(ST+'img/ombre.webp',cv2.cvtColor(im,cv2.COLOR_GRAY2BGR),[cv2.IMWRITE_WEBP_QUALITY,72]); print('ombre',w,h,im[al_>0].mean())
