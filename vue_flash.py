import urllib.request,math,io,concurrent.futures as cf
from PIL import Image
W='https://data.geopf.fr/wmts?SERVICE=WMTS&VERSION=1.0.0&REQUEST=GetTile&TILEMATRIXSET=PM&TILEMATRIX={z}&TILEROW={y}&TILECOL={x}&LAYER=ORTHOIMAGERY.ORTHOPHOTOS&STYLE=normal&FORMAT=image/jpeg'
def tu(z,x,y):
    for k in range(3):
        try:return Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(W.format(z=z,x=x,y=y),headers={'User-Agent':'capiscu.fr'}),timeout=30).read())).convert('RGB')
        except Exception as e:x_=e
    return Image.new('RGB',(256,256),'red')
def vue(n,la,lo,w,h,z,W_,H_):
    N=2**z*256;m=40075016.7*math.cos(math.radians(la))/N;rx=w/2/m;ry=h/2/m;cx=(lo+180)/360*N;cy=(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*N
    a,b,c,d=int((cx-rx)//256),int((cy-ry)//256),int((cx+rx)//256),int((cy+ry)//256);K=[(x,y) for x in range(a,c+1) for y in range(b,d+1)];o=Image.new('RGB',((c-a+1)*256,(d-b+1)*256))
    with cf.ThreadPoolExecutor(12) as ex:
        for (x,y),t in zip(K,ex.map(lambda q:tu(z,*q),K)):o.paste(t,((x-a)*256,(y-b)*256))
    o.crop((int(cx-rx-a*256),int(cy-ry-b*256),int(cx+rx-a*256),int(cy+ry-b*256))).resize((W_,H_),Image.LANCZOS).save(f'res/flash-{n}.jpg',quality=94)
vue('large',42.838,9.477,2800,3500,17,1600,2000)
vue('sud',42.826,9.480,1000,1250,18,2160,2700)
vue('nord',42.849,9.480,1000,1250,18,2160,2700)
vue('marine',42.837,9.480,1000,1250,18,2160,2700)
