import urllib.request,urllib.parse,math,os
os.makedirs('res/temps/vues',exist_ok=True)
P={'centre':(41.9195,8.7385,1500),'port-commerce':(41.9290,8.7440,1500),'cannes-salines':(41.9365,8.7405,1500),'mezzavia':(41.9570,8.7880,2200),'aeroport':(41.9215,8.7960,3000),'sanguinaires':(41.9085,8.6930,2000),'parata':(41.9000,8.6180,2600),'stiletto':(41.9440,8.7620,2000),'porticcio':(41.8840,8.7880,2200),'loretto':(41.9270,8.7230,1600),'baleone':(41.9680,8.8080,2400),'ricanto':(41.9240,8.7690,2000)}
E={'1951':('ORTHOIMAGERY.ORTHOPHOTOS.1950-1965','BDORTHOHISTORIQUE'),'1975':('ORTHOIMAGERY.ORTHOPHOTOS.1965-1980','BDORTHOHISTORIQUE'),'1982':('ORTHOIMAGERY.ORTHOPHOTOS.1980-1995','BDORTHOHISTORIQUE'),'2002':('ORTHOIMAGERY.ORTHOPHOTOS2000-2005','normal'),'2024':('ORTHOIMAGERY.ORTHOPHOTOS2024','normal')}
def merc(la,lo):r=6378137;return r*math.radians(lo),r*math.log(math.tan(math.pi/4+math.radians(la)/2))
for n,(la,lo,w) in P.items():
    x,y=merc(la,lo);h=w/2/math.cos(math.radians(la))
    for e,(l,s) in E.items():
        if os.path.exists(f'res/temps/vues/{n}-{e}.jpg'):continue
        u='https://data.geopf.fr/wms-r/wms?'+urllib.parse.urlencode(dict(SERVICE='WMS',VERSION='1.3.0',REQUEST='GetMap',LAYERS=l,STYLES='' if e<'2000' else s,CRS='EPSG:3857',BBOX=f'{x-h},{y-h},{x+h},{y+h}',WIDTH=900,HEIGHT=900,FORMAT='image/jpeg'))
        try:
            b=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'capiscu.fr'}),timeout=90).read();open(f'res/temps/vues/{n}-{e}.jpg','wb').write(b);print(n,e,len(b),b[:4])
        except Exception as x_:print(n,e,x_,getattr(x_,'read',lambda:b'')()[:200])
