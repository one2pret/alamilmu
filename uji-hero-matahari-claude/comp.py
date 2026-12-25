import sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,CX,CY,R=1080,1920,540,1090,470
D=2*R/109.2   # diameter Bumi (skala)
F=lambda n,s:ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf'%n,s)
def ease(x): x=min(1,max(0,x)); return x*x*(3-2*x)
def dot(layer,cx,cy,d,col):
    S=8;n=int(d)+4;ox,oy=int(cx)-n//2,int(cy)-n//2
    im=Image.new('RGBA',(n*S,n*S),col[:3]+(0,));dr=ImageDraw.Draw(im)
    x,y=(cx-ox)*S,(cy-oy)*S;r=d*S/2;dr.ellipse([x-r,y-r,x+r,y+r],fill=col)
    layer.alpha_composite(im.resize((n,n),Image.LANCZOS),(ox,oy))
def text(layer,s,y,font,fill=(255,255,255),a=1.0):
    if a<=0:return
    im=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    d.text((W/2,y),s,font=font,anchor='mm',fill=fill+(int(255*a),),stroke_width=4,stroke_fill=(0,0,0,int(200*a)))
    layer.alpha_composite(im)
def overlay(t):
    L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L)
    h1=1-ease((t-3.0)/.3); h2=ease((t-3.2)/.3)*(1-ease((t-7.2)/.3)); h3=ease((t-7.4)/.3)
    text(L,'TITIK ITU BUMI.',300,F('Bold',98),a=h1)
    text(L,'Tebak: berapa Bumi selebar Matahari?',400,F('Medium',44),(255,205,120),a=h1)
    n=int(round(1+108*ease((t-3.6)/3.2)))
    if t>=3.4:
        text(L,str(n),300,F('Bold',170),(255,214,110),a=h2); text(L,'Bumi berjajar',420,F('Medium',52),a=h2)
    text(L,'±1,3 JUTA BUMI',290,F('Bold',90),(255,214,110),a=h3)
    text(L,'muat di dalam Matahari',390,F('Medium',48),a=h3)
    # Bumi tunggal + penanda
    ex,ey=232,560
    dot(L,ex,ey,D,(130,200,255,255))
    d.ellipse([ex-30,ey-30,ex+30,ey+30],outline=(255,255,255,230),width=3)
    d.text((ex+48,ey),'BUMI',font=F('Bold',36),anchor='lm',fill=(255,255,255,255))
    if t>=3.3:
        a=ease((t-3.3)/.3)
        d.rounded_rectangle([CX-R-4,CY-13,CX+R+4,CY+13],13,fill=(5,8,20,int(225*a)))
        if t>=3.6:
            for i in range(n):
                dot(L,CX-R+D*(i+.5),CY,D,(150,215,255,255) if i%2==0 else (45,125,235,255))
    text(L,'Tebakanmu tadi berapa?',1640,F('Bold',50),a=ease((t-8.3)/.4))
    text(L,'UKURAN SESUAI SKALA • JARAK TIDAK',1730,F('Medium',30),(215,220,235))
    text(L,'WARNA & PERMUKAAN ILUSTRASI • ANGKA: NASA',1775,F('Medium',27),(170,178,200))
    return np.asarray(L)
def comp(raw,t):
    base=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.uint16)
    o=overlay(t);m=o[...,3]>0;a=o[...,3][m][:,None].astype(np.uint16)
    out=base.copy();out[m]=(base[m]*(255-a)+o[...,:3][m].astype(np.uint16)*a+127)//255
    return out.astype(np.uint8)
a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
p=subprocess.Popen(['./sun',str(a),str(b)],stdout=subprocess.PIPE)
if out=='still':
    for n in range(a,b):
        Image.fromarray(comp(p.stdout.read(W*H*3),n/60)).save('s%d.png'%n)
else:
    e=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    for n in range(a,b): e.stdin.write(comp(p.stdout.read(W*H*3),n/60).tobytes())
    e.stdin.close();e.wait()
