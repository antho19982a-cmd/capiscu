import gzip,numpy as np,json
T={}
def alt(la,lo):
    k=(int(la),int(lo))
    if k not in T:
        try:T[k]=np.frombuffer(gzip.open(f'res/N{k[0]:02}E{k[1]:03}.hgt.gz').read(),'>i2').reshape(3601,3601).astype(float)
        except FileNotFoundError:T[k]=np.zeros((3601,3601))
    a=T[k];i=int(round((1-(la-k[0]))*3600));j=int(round((lo-k[1])*3600));return max(0,np.median(a[max(0,i-1):i+2,max(0,j-1):j+2]))
S=json.load(gzip.open('res/s.json.gz'))['S'];L=[['s'+i,s['la'],s['lo']] for i,s in S.items()]+[['c'+c[0],c[1],c[2]] for c in json.load(open('communes.json'))]
O={}
for n,la,lo in L:
    z=[alt(la,lo)]
    for r in(.5,1.2,2.5,5):
        for a in range(8):z.append(alt(la+r/111.2*np.cos(a*np.pi/4),lo+r/111.2/np.cos(np.radians(la))*np.sin(a*np.pi/4)))
    O[n]=z
json.dump(O,open('res/relief.json','w'))
e=[(s['nom'],s['al'],O['s'+i][0]) for i,s in S.items()];print([x for x in e if abs(x[1]-x[2])>40])
