# Fond de carte de la météo : relief clair, fond transparent
s=open('/home/claude/flash/demain/v.py').read(); exec(s[:s.index('# 1 avalanche')])
import json
al=np.concatenate(cote); x0,y0=al.min(0)-6; x1,y1=al.max(0)+6; sc=.78; Wd,Hd=int((x1-x0)*sc),int((y1-y0)*sc)
q=sc/2; M=np.float32([[q,0,-x0*sc],[0,q,-y0*sc]]); z=cv2.GaussianBlur(DEM,(0,0),1.1); z=cv2.warpAffine(z,M,(Wd,Hd),flags=cv2.INTER_CUBIC); m_=113.4/sc
gx=(np.roll(z,-1,1)-np.roll(z,1,1))/2/m_; gy=(np.roll(z,-1,0)-np.roll(z,1,0))/2/m_
sh=np.clip((1+(gx*.6+gy*.6)*1.1)/np.sqrt(1+gx*gx+gy*gy),.5,1.42)[...,None]
t=np.clip(z/2200,0,1)[...,None]; c=np.array([0x86,0x7A,0x2E],np.float32)*(1-t)+np.array([0xB4,0xA8,0x66],np.float32)*t
im=np.clip(c*sh,0,255).astype(np.uint8); y=int((587-0)*sc/.8); im_=im.copy(); mk=np.zeros((Hd,Wd),np.uint8); mk[int(582*sc/.8):int(590*sc/.8),int(456*sc/.8):int(502*sc/.8)]=255; im=cv2.inpaint(im,mk,4,cv2.INPAINT_TELEA)
a=np.zeros((Hd,Wd),np.uint8)
for p in cote: cv2.fillPoly(a,[np.round((p-np.array([x0,y0]))*sc*16).astype(np.int32)],255,cv2.LINE_AA,4)
cv2.imwrite('/home/claude/site/img/meteo.webp',np.dstack([im,a]),[cv2.IMWRITE_WEBP_QUALITY,88])
P=lambda lo,la:(round((ex(lo,la)[0]-x0)/(x1-x0)*100,1),round((ex(lo,la)[1]-y0)/(y1-y0)*100,1))
V=[('Macinaghju','au Cap Corse',42.959,9.452,0),('Bastia','à Bastia',42.702,9.451,0),('Calvi','à Calvi',42.566,8.757,1),('Portu','à Porto',42.265,8.694,1),('Corti','à Corte',42.310,9.149,0),('Aleria','à Aléria',42.104,9.513,0),('Aiacciu','à Ajaccio',41.919,8.738,0),('Zonza','à Zonza',41.749,9.171,0),('Prupià','à Propriano',41.676,8.904,1),('Portivechju','à Porto-Vecchio',41.591,9.279,0),('Bunifaziu','à Bonifacio',41.387,9.157,1)]
json.dump([[n,f,la,lo,*P(lo,la),g] for n,f,la,lo,g in V],open('/home/claude/site/src/villes.json','w'),ensure_ascii=False); print(Wd,Hd,[(v[0],P(v[3],v[2])) for v in V])
