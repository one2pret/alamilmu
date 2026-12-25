import sys,subprocess,math,json,ctypes,numpy as np,cv2
sys.path.insert(0,'.')
from functools import lru_cache
import random
from gerak import *
from gerak import spr as spr0
from PIL import Image,ImageDraw
DUR=75.6;NF=int(round(DUR*60))
lib=ctypes.CDLL('./mat.so');FP=ctypes.POINTER(ctypes.c_float)
def matahari(**k):
    d=dict(t=0,zoom=1,F1=-9,F2=-9,F3=-9,cor=1,rad=2,app=1,Fw=9,lim=1,bri=1,da=1);d.update(k)
    p=np.array(list(d.values()),np.float32);b=np.empty((H,W,3),np.uint8)
    lib.gambar(p.ctypes.data_as(FP),b.ctypes.data_as(ctypes.c_void_p));return b
BG=matahari(cor=0,da=0)
def sw(t,a,d,m=1.55):return -9 if t<=a else 9 if t>=a+d else -m+2*m*e((t-a)/d)
def hantu(f,t):      # Matahari redup sebagai konteks adegan 4 (ulasan Muse)
    g=(.17*e((t-22.5)/1.6)+.11*e((t-29.2)/1.0))*(1-e((t-35.6)/1.2))
    return cv2.add(f,cv2.convertScaleAbs(SUNG(),alpha=g)) if g>.002 else f
@lru_cache(None)
def SUNG():return matahari(t=21)
def ts(t):           # permukaan berhenti saat F1/F2 dijelaskan, lalu menyusul
    if t<41.7 or t>47.3:return t
    if t<44.2:return 41.7
    u=(t-44.2)/3.1;d=5.6;m=3.1   # Hermite: mulai diam, akhir kecepatan 1
    return 41.7+d*(3*u*u-2*u**3)+m*(u**3-u*u)
ZB=16.0
def latar(t):
    if t<21.3:
        return matahari(t=t,F1=sw(t,18.2,1.1),F2=sw(t,19.15,1.1),F3=sw(t,20.1,1.1),cor=1-e((t-18.3)/1.1))
    if t<35.8:return hantu(BG.copy(),t)
    if t<58.1+1.4:
        z=math.exp((math.log(3.2)*e((t-37.0)/1.7)+math.log(ZB/3.2)*e((t-40.1)/1.6))*(1-e((t-44.3)/2.3)))
        app=1.02*e((t-38.0)/1.8) if t>38 else 0
        rad=.17+1.15*e((t-40.1)/1.6)
        f=matahari(t=ts(t),zoom=z,da=e((t-35.8)/.9),app=app,rad=rad if t<41.7 else 2,Fw=sw(t,47.3,2.2),
            lim=e((t-52.9)/1.7),bri=.86+.14*e((t-51.5)/1.2),cor=e((t-55.8)/2.0))
        return hantu(f,t) if t<37 else f
    if t<60.45 or t>68.05:
        f=matahari(t=t)
        b=e((t-(DUR-.9))/.9)
        if b>0:f=cv2.addWeighted(matahari(t=t-DUR),b,f,1-b,0)
        return f
    return None
# subtitle dari waktu kata
K=json.load(open('kata_al.json'));CH=[]
PAKSA={i for i,(q,w,a,b) in enumerate(K) if (w,round(a)) in {('satu',12),('sama',4),('cuma',24),('penyusun',27),('sudah',66),('lihat',70),('mau',73)}}
assert len(PAKSA)==7
def flush(c):
    if c:CH.append(c)
cur=[]
for i,(s,w,a,b) in enumerate(K):
    w=w.replace('efpees.','FPS.')
    if cur and (i in PAKSA or cur[0][3]!=s or len(' '.join(x[0] for x in cur)+' '+w)>36 or cur[-1][0][-1] in '.?:' or (cur[-1][0][-1]==',' and len(cur)>1)):flush(cur);cur=[]
    cur.append((w,a,b,s))
flush(cur)
CH=[(c[0][1],c[-1][2],' '.join(x[0] for x in c),[x[1] for x in c]) for c in CH]
def subs(fr,t):
    for i,(a,b,s,ws) in enumerate(CH):
        nx=CH[i+1][0] if i+1<len(CH) else 99
        end=min(b+.35,nx)
        if a<=t<end:
            h=max(0,sum(t>=w for w in ws)-1);y=462 if 49.7<t<57.9 else 396
            blit(fr,spr(s,44 if len(s)<32 else 40,WHITE,bg=215,hot=h),CX,y,min(1,(t-a+.1)/.1,(end-t)/.1 if nx-end>.05 else 1))
def src(fr,s,a):blit(fr,spr(s,26,(225,230,240),bg=190,name='Medium'),CX,1222,a)
@lru_cache(None)
def rumus(s,size,col=GOLD):   # ^{} _{} + pil
    import re
    seg=[(m[1] or m[2] or m[3],1 if m[1] else -1 if m[2] else 0) for m in re.finditer(r'\^\{(.*?)\}|_\{(.*?)\}|([^\^_]+)',s)]
    sm=int(size*.62);w=sum((S(sm) if k else S(size)).getlength(q) for q,k in seg);assert w<930
    im=Image.new('RGBA',(int(w)+70,int(size*2)),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle([0,0,im.width-1,im.height-1],26,fill=(6,8,18,215));x=35
    for q,k in seg:
        f=S(sm) if k else S(size);d.text((x,size-k*.3*size if k>0 else size+(.24*size if k<0 else 0)),q,font=f,anchor='lm',fill=col);x+=f.getlength(q)
    return np.array(im)
# rumus cahaya melingkar
GL=[]
seq=[(c,0) for c in 'terang = 0,56 + 0,44 · μ']+[(c,1) for c in '0,55'];RR=R+46
tot=sum(S(25 if k else 38).getlength(c) for c,k in seq);an=-tot/RR/2
for c,k in seq:
    f=S(25 if k else 38);w=f.getlength(c);am=an+w/RR/2;an+=w/RR
    if c!=' ':
        im=Image.new('RGBA',(90,90),(0,0,0,0));ImageDraw.Draw(im).text((45,58),c,font=f,anchor='ms',fill=GOLD+(255,),stroke_width=2,stroke_fill=(0,0,0,255));GL.append((np.array(im.rotate(-math.degrees(am),resample=Image.BICUBIC)),am,RR+(18 if k else 0)))
q=random.Random(7);pts=[]
while len(pts)<6000:
    p=[q.uniform(-1,1) for _ in range(3)]
    if sum(v*v for v in p)<.97:pts.append(p)
PT=np.array(pts)
@lru_cache(None)
def thumbs():return [cv2.resize(matahari(t=60+i*1.7)[300:1300,40:1040],(250,250),interpolation=cv2.INTER_AREA) for i in range(9)]
def pita(fr,t,a):
    o=fr.copy();y0,y1=490,850;o[y0:y1]=(16,18,30);off=(t-60.4)*270*8/7.6+1e-6
    for x in np.arange(-(off%54)-54,W+54,54):
        for y in(504,814):cv2.rectangle(o,(int(x),y),(int(x)+30,y+22),(84,94,120),-1,cv2.LINE_AA)
    th=thumbs();n=int(off//270)
    for i in range(-3,5):
        x=CX+(i+n)*270-off;im=th[(i+n)%9];X=int(round(x-125));x0,x1=max(0,X),min(W,X+250)
        if x1>x0:o[545:795,x0:x1]=im[:,x0-X:x1-X]
    cv2.addWeighted(o,a,fr,1-a,0,fr)
def kecil(full,base,q):   # frame penuh menyusut ke satu petak film
    s=1+(.25-1)*q;cy=800+(670-800)*q;M=np.float32([[s,0,CX-s*CX],[0,s,cy-s*800]])
    im=cv2.warpAffine(full,M,(W,H),flags=cv2.INTER_AREA if s<.6 else cv2.INTER_LINEAR)
    hw=540+(125-540)*q;ht=800+(125-800)*q;hb=1120+(125-1120)*q
    x0,x1,y0,y1=int(round(CX-hw)),int(round(CX+hw)),int(round(max(0,cy-ht))),int(round(min(H,cy+hb)))
    base[y0:y1,x0:x1]=im[y0:y1,x0:x1];return base
def penanda(fr,t,mk,pulse):
    if mk<=0:return
    patch(fr,EX,EY,1,0) if mk>.5 else None
    ell(fr,EX,EY,30,30,WHITE,3,mk);blit(fr,spr('BUMI',34,WHITE),EX,EY-56,mk)
    if pulse:
        z=(t%1.2)/1.2;ell(fr,EX,EY,30+50*z,30+50*z,BLUE,4,mk*(1-z)*.9)
SK='UKURAN SESUAI SKALA • JARAK TIDAK • WARNA ILUSTRASI'
@lru_cache(None)
def contoh_jarak():  # cari satu titik contoh yang dua benih terdekatnya benar-benar terlihat di permukaan
    p=np.zeros(12,np.float32);p[0]=41.7;p[1]=ZB;a=[np.empty((H,W),np.float32) for _ in range(3)]
    lib.peta(p.ctypes.data_as(FP),*[q.ctypes.data_as(FP) for q in a]);f1,f2,idd=a;px=R*ZB/34
    y0,y1,x0,x1=480,1010,90,990;S={}
    for i in np.unique(idd[y0:y1,x0:x1]):
        m=np.where(idd==i,f1,9);k=int(m.argmin());y,x=divmod(k,W)
        if m[y,x]<.24:S[float(i)]=(x,y)
    best=None
    for y in range(600,900,5):
        for x in range(280,800,5):
            i=float(idd[y,x])
            if i not in S:continue
            q=sorted((math.hypot(x-u,y-v),j) for j,(u,v) in S.items())
            if len(q)<2 or q[0][1]!=i:continue
            d1,d2=q[0][0],q[1][0]
            er=abs(d1/px-f1[y,x])+abs(d2/px-f2[y,x])
            A=S[i];B=S[q[1][1]];co=((A[0]-x)*(B[0]-x)+(A[1]-y)*(B[1]-y))/(d1*d2+1e-6)
            if d1<.3*px or d2<d1*1.3 or co>0:continue
            c=er+.0004*math.hypot(x-540,y-750)
            if best is None or c<best[0]:best=(c,er,(x,y),A,B,d1/px,d2/px,float(f1[y,x]),float(f2[y,x]))
    return best
def jarak(fr,t):
    a=win(t,41.7,44.0,.25)
    if a<=0:return
    _,_,C0,A,B,*_=contoh_jarak();o=fr.copy()
    o[:]=(o*.55).astype(np.uint8)
    for Q,col,st in((A,BLUE,42.0),(B,GOLD,42.45)):
        k=e((t-st)/.4)
        if k>0:
            q=(C0[0]+(Q[0]-C0[0])*k,C0[1]+(Q[1]-C0[1])*k)
            line(o,*C0,*q,(0,0,0),15);line(o,*C0,*q,col,8)
        cv2.circle(o,Q,15,(0,0,0),-1,cv2.LINE_AA);cv2.circle(o,Q,11,col,-1,cv2.LINE_AA)
    cv2.circle(o,C0,17,(0,0,0),-1,cv2.LINE_AA);cv2.circle(o,C0,12,WHITE,-1,cv2.LINE_AA)
    for s,Q,col,st in(('F_{1}',A,BLUE,42.1),('F_{2}',B,GOLD,42.55)):
        dx,dy=Q[0]-C0[0],Q[1]-C0[1];l=math.hypot(dx,dy);blit(o,rumus(s,40,col),Q[0]+dx/l*88,Q[1]+dy/l*70,e((t-st)/.3))
    cv2.addWeighted(o,a,fr,1-a,0,fr)
def bingkai(t):
    fr=latar(t)
    if fr is None:fr=BG.copy()
    # 1-3
    if t<21.3 or t>=68:
        dm=win(t,9.3,15.2,.6)
        if dm>0:fr=cv2.convertScaleAbs(fr,alpha=1-.62*dm)
    if t<22.7:
        penanda(fr,t,1-win(t,6.3,15.2) if t<16 else 1-e((t-22.2)/.4),t<6.2 or t>20.9)
        blit(fr,spr('TITIK INI BUMI',88,WHITE),CX,236,1-e((t-5.9)/.4))
        blit(fr,rumus('? × Bumi = Matahari',58),CX,960,win(t,2.7,5.95))
    if 6.2<t<9.8:
        a=win(t,6.3,9.35,.3);n=int(round(1+108*e((t-6.4)/2.3)));o=fr.copy()
        cv2.rectangle(o,(CX-R-6,CY-15),(CX+R+6,CY+15),(6,8,18),-1)
        for i in range(n):cv2.circle(o,(int((CX-R+D*(i+.5))*16),CY*16),int(D/2*16),(150,215,255) if i%2==0 else (45,125,235),-1,cv2.LINE_AA,4)
        cv2.addWeighted(o,a,fr,1-a,0,fr)
        blit(fr,spr(str(n),190,GOLD),CX,600,a);blit(fr,spr('BUMI BERJAJAR',54,WHITE),CX,900,a)
    if 9.2<t<15.8:
        a=win(t,9.25,15.2,.45);A=e((t-9.6)/1.4);B=e((t-10.9)/1.5);th=.16*min(max(t-10.9,0),2.9)
        x,y,z=PT.T;X=x*(1-B)+B*(x*math.cos(th)+z*math.sin(th));Z=B*(-x*math.sin(th)+z*math.cos(th));o=fr.copy();oo=np.argsort(Z)
        for i in oo:
            v=1-B*(.62*(1-(Z[i]+1)/2));cv2.circle(o,(int((CX+X[i]*R)*16),int((CY+y[i]*A*R)*16)),int(D/2*16),(int(105*v),int(190*v),int(255*v)),-1,cv2.LINE_AA,4)
        cv2.addWeighted(o,a,fr,1-a,0,fr)
        blit(fr,spr('±1,3 JUTA BUMI',88,GOLD,bg=215),CX,740,win(t,11.6,15.1));blit(fr,spr('perbandingan volume',42,WHITE,bg=215),CX,862,win(t,12.0,15.1))
        blit(fr,rumus('109 × 109 × 109 ≈ 1,3 juta',50),CX,1080,win(t,10.9,15.1))
    # 4
    if 22.2<t<34.9:
        z=e((t-22.6)/2.2);k=e((t-28.55)/1.3)
        if t<28.55:c=34**z;x=EX+(CX-EX)*z;y=EY+(690-EY)*z
        else:c=34**(1-k);x=CX+(-R+D/2)*k;y=690+(CY-690)*k
        if t<34.7:patch(fr,x,y,c,min(1,max(0,(c-1.5)/10)))
    L=e((t-30.0)/2.2)
    if L>0 and t<37.2:
        xe=CX-R+2*R*L;b=e((t-34.5)/1.6);al=1-e((t-36.2)/.7)
        if b>0:ell(fr,CX,CY,R,max(.5,R*b),GOLD,6,al)
        lo=1-e((t-34.5)/1.0)
        if lo>0:
            o=fr.copy();line(o,CX-R,CY,xe,CY,GOLD,6)
            for v in(CX-R,xe):line(o,v,CY-24,v,CY+24,GOLD,6)
            cv2.addWeighted(o,lo,fr,1-lo,0,fr)
    blit(fr,spr('LANGKAH 1 • SKALA',38,BLUE),CX,250,win(t,21.24,34.0))
    blit(fr,spr('BUMI: ± 9 PIKSEL',46,BLUE),CX,960,win(t,24.7,28.3))
    blit(fr,rumus('8,6 px × 109,2 ≈ 940 px',52),CX,960,win(t,29.3,34.2))
    # 5
    jarak(fr,t)
    blit(fr,spr('LANGKAH 2 • POLA',38,BLUE,bg=200),CX,250,win(t,36.4,43.5))
    blit(fr,spr('LANGKAH 2 • TEKSTUR PROSEDURAL',38,BLUE,bg=200),CX,250,win(t,43.8,48.6))
    blit(fr,rumus('pola = F_{2} − F_{1}',58),CX,1080,win(t,42.9,47.4))
    # 6
    blit(fr,spr('LANGKAH 3 • CAHAYA',38,BLUE),CX,236,win(t,49.8,56.2))
    if 51.4<t<58:
        for i,(im,am,r) in enumerate(GL):
            a=e((t-51.5-i*.045)/.3)*(1-e((t-56.4-i*.03)/.8));r+=70*e((t-56.4-i*.03)/1.0);blit(fr,im,CX+r*math.sin(am),CY-r*math.cos(am),a)
    # 7
    if 59.3<t<69.3:
        q=e((t-59.4)/1.0)*(1-e((t-68.1)/1.0))
        if q>0:
            base=BG.copy();pita(base,min(max(t,60.4),68.0),e((q-.55)/.45))
            fr=kecil(fr,base,q) if t<60.45 or t>68.05 else base
        blit(fr,spr('%d'%round(60*e((t-60.3)/1.0)),150,GOLD),CX,965,win(t,60.4,62.3,.25));blit(fr,spr('GAMBAR DALAM 1 DETIK',44,WHITE),CX,1070,win(t,60.4,62.3,.25))
        blit(fr,spr('60 FPS',150,GOLD),CX,965,win(t,62.7,67.7,.25))
        blit(fr,rumus('10 detik × 60 FPS = 600 gambar',44),CX,1090,win(t,64.9,67.9))
    blit(fr,spr('LANGKAH 4 • GERAK',38,BLUE),CX,250,win(t,58.1,67.9))
    # 8
    if t>69.0:penanda(fr,t,e((t-69.1)/.4),True)
    if t>DUR-.9:blit(fr,spr('TITIK INI BUMI',88,WHITE),CX,236,e((t-(DUR-.9))/.8))
    # keterangan bawah
    I=[(-1,9.2,SK),(9.4,15.2,'TITIK BIRU HANYA MEWAKILI • SUMBER: NASA, UCAR'),(15.5,22.4,SK),(22.7,29.6,'BUMI SEDANG DIPERBESAR'),(29.9,36.8,SK),(37.2,41.5,'PERMUKAAN DIPERBESAR • ILUSTRASI'),(41.8,47.4,'F₁ = JARAK KE TITIK TERDEKAT • F₂ = KE TITIK KEDUA'),(49.9,51.3,'WARNA DAN PERMUKAAN ILUSTRASI'),(51.6,57.2,'μ = 1 DI TENGAH, 0 DI TEPI'),(57.6,68.6,'WARNA DAN PERMUKAAN ILUSTRASI'),(69.2,71.6,SK),(71.9,DUR-1.2,'SUMBER ANGKA: NASA, UCAR'),(DUR-.9,99,SK)]
    for a,b,s in I:
        w=win(t,a,b,.25)
        if w>0:
            if '₁' in s or 'μ' in s:blit(fr,ket(s),CX,1222,w)
            else:src(fr,s,w)
    subs(fr,t);return fr
@lru_cache(None)
def ket(s):
    from PIL import ImageFont
    f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',28);w=f.getlength(s);im=Image.new('RGBA',(int(w)+70,49),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle([0,0,im.width-1,48],24,fill=(6,8,18,200));d.text((35,24),s,font=f,anchor='lm',fill=(225,230,240));return np.array(im)
if __name__=='__main__':
    if sys.argv[1]=='teks':
        for c in CH:print(round(c[0],2),c[2],int(P(44 if len(c[2])<32 else 40).getlength(c[2])))
        sys.exit()
    if sys.argv[1]=='cek':
        T=[float(x) for x in sys.argv[2:]];w=270;ims=[cv2.resize(bingkai(t)[150:1330],(w,295),interpolation=cv2.INTER_AREA) for t in T]
        c=7;rows=-(-len(ims)//c);sh=np.zeros((rows*295,c*w,3),np.uint8)
        for i,m in enumerate(ims):sh[i//c*295:i//c*295+295,i%c*w:i%c*w+w]=m
        Image.fromarray(sh).save('cek.png')
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3])
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-threads','1','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(bingkai(n/60).tobytes())
        p.stdin.close();p.wait()
