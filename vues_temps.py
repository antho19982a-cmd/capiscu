import urllib.request,math,os,io,concurrent.futures as cf
from PIL import Image
P={'centre':(41.9195,8.7385,1500),'port-commerce':(41.9290,8.7440,1500),'cannes-salines':(41.9365,8.7405,1500),'mezzavia':(41.9570,8.7880,2200),'aeroport':(41.9215,8.7960,3000),'sanguinaires':(41.9085,8.6930,2000),'parata':(41.9000,8.6180,2600),'stiletto':(41.9440,8.7620,2000),'porticcio':(41.8840,8.7880,2200),'loretto':(41.9270,8.7230,1600),'baleone':(41.9680,8.8080,2400),'ricanto':(41.9240,8.7690,2000)}
E={'1951':'ORTHOIMAGERY.ORTHOPHOTOS.1950-1965','1975':'ORTHOIMAGERY.ORTHOPHOTOS.1965-1980','1982':'ORTHOIMAGERY.ORTHOPHOTOS.1980-1995'}
def tu(l,z,x,y):
    u=f'https://data.geopf.fr/wmts?SERVICE=WMTS&VERSION=1.0.0&REQUEST=GetTile&LAYER={l}&STYLE=BDORTHOHISTORIQUE&FORMAT=image/png&TILEMATRIXSET=PM&TILEMATRIX={z}&TILEROW={y}&TILECOL={x}'
    for _ in range(3):
        try:return Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'capiscu.fr'}),timeout=60).read())).convert('RGB')
        except Exception as e:x_=e
    print(l,z,x,y,x_);return Image.new('RGB',(256,256),'red')
for n,(la,lo,w) in P.items():
    z=17;N=2**z*256;fx=lambda lo:(lo+180)/360*N;fy=lambda la:(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N
    r=w/2/(40075016.7*math.cos(math.radians(la))/N);cx,cy=fx(lo),fy(la);a,b,c,d=int((cx-r)//256),int((cy-r)//256),int((cx+r)//256),int((cy+r)//256)
    for e,l in E.items():
        o=Image.new('RGB',((c-a+1)*256,(d-b+1)*256));K=[(x,y) for x in range(a,c+1) for y in range(b,d+1)]
        with cf.ThreadPoolExecutor(8) as ex:
            for (x,y),t in zip(K,ex.map(lambda q:tu(l,z,*q),K)):o.paste(t,((x-a)*256,(y-b)*256))
        o.crop((int(cx-r-a*256),int(cy-r-b*256),int(cx+r-a*256),int(cy+r-b*256))).resize((900,900),Image.LANCZOS).save(f'res/temps/vues/{n}-{e}.jpg',quality=90);print(n,e)
