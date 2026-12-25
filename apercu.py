import json,sys
from PIL import Image,ImageDraw,ImageFont
N=sys.argv[1];G=sys.argv[2].split(',');A='/home/claude/site/attente/histoire/'
F='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf';D=A+'img/';BG=(10,52,58)
J=json.load(open('/tmp/te/v3.json'));L={v[0]:k for k,v in json.load(open(f'/home/claude/rech/res/histoire/lot{N}.json')).items()}
H={};exec(open(A+f'lot{N}.py').read(),{'HIS':H});ft=ImageFont.truetype(F,44);f2=ImageFont.truetype(F,34);Pg=[]
for k in J:
    a=Image.open(f'/tmp/te/hi-{k}-390.png').convert('RGB');P=Image.new('RGB',(1680,max(a.height,2020)),BG);P.paste(a,(0,0));d=ImageDraw.Draw(P);y=60
    for e,t in(('avant',H[k]['an']),('2024','2024')):
        d.text((800,y),t,font=ft,fill='white');P.paste(Image.open(D+k+'-'+e+'.webp').convert('RGB').resize((860,860)),(800,y+70));y+=980
    Pg.append(P.resize((1260,int(P.height*.75)),Image.LANCZOS))
Pg[0].save(A+f'50-villages-lot-{N}.pdf',save_all=True,append_images=Pg[1:],quality=78,resolution=110)
W=520;P=Image.new('RGB',(W*4+50,(W+80)*3+10),BG);d=ImageDraw.Draw(P)
for i,k in enumerate(G):
    x=(i%2)*(2*W+40)+5;y=(i//2)*(W+80);d.text((x+10,y+20),f'{L[k]}, {H[k]["an"]} et 2024',font=f2,fill='white')
    for j,e in enumerate(('avant','2024')):P.paste(Image.open(D+k+'-'+e+'.webp').convert('RGB').resize((W-4,W-4)),(x+j*W,y+72))
P.save(A+f'Avant-apres-lot-{N}.png');P.resize((P.width*3//4,P.height*3//4)).save('/tmp/te/av.jpg')
C=[Image.open(f'/tmp/te/hi-{k}-390.png').convert('RGB') for k in('biguglia','eccica-suarella','ventiseri','cuttoli-corticchiato','bastelicaccia')]
P=Image.new('RGB',(800*5,max(c.height for c in C)),'white')
for i,c in enumerate(C):P.paste(c,(i*800,0))
P.thumbnail((2000,2400));P.save('/tmp/te/vu.jpg',quality=85)
