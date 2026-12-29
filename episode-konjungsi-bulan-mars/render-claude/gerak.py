import sys,subprocess,math,numpy as np,cv2
from functools import lru_cache
from PIL import Image,ImageDraw,ImageFont
W,H,CX,CY,R=1080,1920,540,800,470;D=2*R/109.18;FPS=60;T=18.5;SUN=360
G='/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf'
P=lru_cache(None)(lambda s,n='Bold':ImageFont.truetype(G%n,s))
S=lru_cache(None)(lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf',s))
GOLD=(255,214,110);BLUE=(120,200,255);WHITE=(255,255,255)
def e(x):x=min(1,max(0,x));return x*x*(3-2*x)
def win(t,a,b,f=.35):return e((t-a)/f)*(1-e((t-b)/f))
def blit(fr,im,x,y,a=1):
    if a<=.003:return
    h,w=im.shape[:2];x=int(round(x-w/2));y=int(round(y-h/2));x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    s=im[y0-y:y1-y,x0-x:x1-x];al=s[...,3:].astype(np.float32)*(a/255);b=fr[y0:y1,x0:x1]
    fr[y0:y1,x0:x1]=(b*(1-al)+s[...,:3]*al+.5).astype(np.uint8)
@lru_cache(None)
def spr(s,size,col,kind='P',bg=0,hot=-1,name='Bold'):
    f=S(size) if kind=='S' else P(size,name);w=f.getlength(s);assert w<940,(s,w)
    im=Image.new('RGBA',(int(w)+70,int(size*1.9)),(0,0,0,0));d=ImageDraw.Draw(im)
    if bg:d.rounded_rectangle([0,0,im.width-1,im.height-1],26,fill=(6,8,18,bg))
    x=35
    for i,q in enumerate(s.split(' ')):
        d.text((x,im.height/2),q,font=f,anchor='lm',fill=GOLD if i==hot else col,stroke_width=0 if bg else 3,stroke_fill=(0,0,0));x+=f.getlength(q+' ')
    return np.array(im)
SUBS=[(.5,2.4,'Matahari di layar ini bukan foto.'),(2.5,4.3,'Begini cara membuatnya.'),(6.3,7.4,'Pertama, skala.'),(7.6,10.3,'Lebar Bumi cuma sekitar 9 piksel,'),(10.5,12.4,'titik kecil penyusun gambar.'),(12.6,13.7,'Kalikan 109,'),(13.8,15.4,'dan kita dapat lebar Matahari.')]
def subs(fr,t):
    for a,b,s in SUBS:
        if a-.05<=t<b+.1:
            q=s.split(' ');c=np.cumsum([len(z)+1 for z in q]);h=int(np.searchsorted(c,(t-a)/(b-a)*c[-1],side='right'));h=min(max(h,0),len(q)-1)
            blit(fr,spr(s,44,WHITE,bg=215,hot=h),CX,396,min(1,(t-a+.05)/.12,(b+.1-t)/.12))
# petak piksel Bumi 11x11
N=11;yy,xx=np.mgrid[0:N*16,0:N*16];cov=(((xx+.5)/16-N/2)**2+((yy+.5)/16-N/2)**2<(D/2)**2).reshape(N,16,N,16).mean((1,3))
def patch(fr,cx,cy,c,grid):
    n=int(N*c)+4;x0,y0=cx-N*c/2,cy-N*c/2;ox,oy=math.floor(x0)-1,math.floor(y0)-1
    M=np.float32([[c,0,x0-ox+c/2-.5],[0,c,y0-oy+c/2-.5]])
    small=np.zeros((N,N,4),np.float32);bg=np.array((12,18,36));small[...,:3]=bg+(np.array(BLUE)-bg)*cov[...,None]
    small[...,3]=np.maximum(cov,grid)*255
    if c<1.5:small[...,:3]=BLUE
    im=cv2.warpAffine(small,M,(n+2,n+2),flags=cv2.INTER_NEAREST if c>4 else cv2.INTER_LINEAR).clip(0,255).astype(np.uint8)
    if grid>.05 and c>6:
        for i in range(N+1):
            q=int(round(x0-ox+i*c));w=int(round(y0-oy+i*c));a=.75*grid
            im[:,max(q-1,0):q+1,:3]=(im[:,max(q-1,0):q+1,:3]*(1-a)).astype(np.uint8);im[max(w-1,0):w+1,:,:3]=(im[max(w-1,0):w+1,:,:3]*(1-a)).astype(np.uint8)
    blit(fr,im,ox+(n+2)/2,oy+(n+2)/2)
def ell(fr,cx,cy,a,b,col,w,al):
    if al<=0:return
    o=fr.copy();cv2.ellipse(o,(int(cx*16),int(cy*16)),(int(a*16),int(b*16)),0,0,360,col,w,cv2.LINE_AA,4);cv2.addWeighted(o,al,fr,1-al,0,fr)
def line(fr,x0,y0,x1,y1,col,w):cv2.line(fr,(int(x0*16),int(y0*16)),(int(x1*16),int(y1*16)),col,w,cv2.LINE_AA,4)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);rr=np.hypot(xx+.5-CX,yy+.5-CY);mu=np.sqrt(np.clip(1-(rr/R)**2,0,1));m0=60+75*mu**.55
BALL=np.stack([m0*1.25,m0*.72,m0*.35],-1).astype(np.uint8);DISC=np.clip(R-rr+.5,0,1)[...,None]
EX,EY=120,1140
def draw(fr,t):
    z=e((t-7.4)/2.1);k=e((t-12.3)/1.3)          # membesar, lalu kembali
    if t<12.3: c=34**z;x=EX+(CX-EX)*z;y=EY+(690-EY)*z
    else: c=34**(1-k);x=CX+(CX-R+D/2-CX)*k;y=690+(CY-690)*k
    if t>=17.0:
        a=e((t-17)/.8);y0,y1,x0,x1=CY-R-2,CY+R+2,CX-R-2,CX+R+2
        al=DISC[y0:y1,x0:x1]*a;fr[y0:y1,x0:x1]=(fr[y0:y1,x0:x1]*(1-al)+BALL[y0:y1,x0:x1]*al).astype(np.uint8)
    L=e((t-13.6)/1.6)
    if L>0:                                      # garis ukur = garis tengah, melengkung jadi lingkaran
        xe=CX-R+2*R*L;b=e((t-15.5)/1.7);al=1-e((t-17.5)/.6)
        if b>0:ell(fr,CX,CY,R,max(.5,R*b),GOLD,6,al)
        lo=1-e((t-15.5)/1.0)
        if lo>0:
            o=fr.copy();line(o,CX-R,CY,xe,CY,GOLD,6);h=24
            line(o,CX-R,CY-h,CX-R,CY+h,GOLD,6);line(o,xe,CY-h,xe,CY+h,GOLD,6);cv2.addWeighted(o,lo,fr,1-lo,0,fr)
    pa=1-e((t-15.4)/.4)
    if pa>.5: patch(fr,x,y,c,min(1,max(0,(c-1.5)/10)))
    mk=1-e((t-7.5)/.5)                           # penanda Bumi
    if mk>0:
        ell(fr,EX,EY,30,30,WHITE,3,mk);blit(fr,spr('BUMI',34,WHITE),EX,EY-56,mk)
        if t>5.5:
            q=((t-5.5)%1.2)/1.2;ell(fr,EX,EY,30+55*q,30+55*q,BLUE,3,mk*(1-q)*.8)
    blit(fr,spr('LANGKAH 1 • SKALA',38,BLUE),CX,250,win(t,6.3,15.4))
    blit(fr,spr('BUMI: ± 9 PIKSEL',46,BLUE),CX,960,win(t,9.6,12.0))
    blit(fr,spr('8,6 px × 109,2 ≈ 940 px',54,GOLD,'S'),CX,960,win(t,12.7,15.55))
    big=win(t,7.6,13.3)
    blit(fr,spr('UKURAN SESUAI SKALA • JARAK TIDAK • WARNA ILUSTRASI',26,(225,230,240),bg=190,name='Medium'),CX,1222,1-big)
    blit(fr,spr('BUMI SEDANG DIPERBESAR',26,(225,230,240),bg=190,name='Medium'),CX,1222,big)
    subs(fr,t);return fr
if __name__=='__main__':
    a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
    def bgs():
        if a<SUN:
            p=subprocess.Popen(['./peel',str(a),str(min(b,SUN))],stdout=subprocess.PIPE)
            for _ in range(a,min(b,SUN)):yield np.frombuffer(p.stdout.read(W*H*3),np.uint8).reshape(H,W,3).copy()
        if b>SUN:
            z=np.frombuffer(subprocess.run(['./peel',str(SUN),str(SUN+1)],stdout=subprocess.PIPE).stdout,np.uint8).reshape(H,W,3)
            for _ in range(max(a,SUN),b):yield z.copy()
    if out=='still':
        for n in map(int,sys.argv[4:]):
            z=np.frombuffer(subprocess.run(['./peel',str(min(n,SUN)),str(min(n,SUN)+1)],stdout=subprocess.PIPE).stdout,np.uint8).reshape(H,W,3).copy();Image.fromarray(draw(z,n/60)).save('g%04d.png'%n)
    else:
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for n,f in zip(range(a,b),bgs()):p.stdin.write(draw(f,n/60).tobytes())
        p.stdin.close();p.wait()
