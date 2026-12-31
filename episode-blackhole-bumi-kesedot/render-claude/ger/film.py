import sys,os,subprocess,json,math,random
D_=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.chdir(D_);sys.path.insert(0,D_)
from pembuka4 import *
import film4 as FM, cairocffi as C
ND=63.8;KG=json.load(open('ger/al/kata.json'))
def w(k,n=0,akhir=False):return [q for q in KG if q[1].strip('.,?').lower()==k][n][3 if akhir else 2]
# ---------- subtitle
CHG=[];cur=[]
PAKSA={('kok',1),('menutup',3),('kira-kira',8),('jauh',13),('Hampir',14),('lebih',15),('besarnya',20),('ke',25),('cara',30),('ke',34),('jadi',42),('menjauh',47),('bakal',54)}
def fl():
    global cur
    if cur:CHG.append((cur[0][2],cur[-1][3],' '.join(q[1] for q in cur),[q[2] for q in cur],0));cur=[]
for q in KG:
    if cur and ((q[1],int(q[2])) in PAKSA or cur[0][0]!=q[0] or cur[-1][1][-1] in '.?' or (cur[-1][1][-1]==',' and len(cur)>2) or len(' '.join(c[1] for c in cur)+' '+q[1])>37):fl()
    cur.append(q)
fl()
def sub(fr,t):FM.CH=CHG;FM.CLK=t;subs(fr,t)
# ---------- bahan
BL=cv2.cvtColor(cv2.imread('ger/bulan.png',-1),cv2.COLOR_BGRA2RGBA);KO=np.load('ger/korona.npy');BM=cv2.cvtColor(cv2.imread('ger/bumi.png',-1),cv2.COLOR_BGRA2RGBA)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def matahari2(t,x,y,R_,cor=1):
    p=np.array([t,R_/470,-9,-9,-9,cor,2,1,9,1,1,1],np.float32);b=np.empty((H,W,3),np.uint8);L2.pusat(x,y);L2.gambar(p.ctypes.data_as(FP),b.ctypes.data_as(ctypes.c_void_p));return b
def tempel(fr,im,x,y,r,a=1):          # cakram bertekstur, tepi halus pada posisi pecahan piksel
    n=im.shape[0];s=2*r/n;m=int(2*r)+6;x0,y0=math.floor(x-m/2),math.floor(y-m/2)
    if s<.5:im=mip(im is BL,max(1,int(.8/s)));s=2*r/im.shape[0]
    M=np.float32([[s,0,x-x0-r],[0,s,y-y0-r]]);o=cv2.warpAffine(im,M,(m,m),flags=cv2.INTER_LINEAR);blit(fr,o,x0+m/2,y0+m/2,a)
@lru_cache(None)
def mip(b,k):
    im=(BL if b else BM);n=max(8,im.shape[0]//k);f=im.astype(np.float32);f[...,:3]*=f[...,3:]/255;f=cv2.resize(f,(n,n),interpolation=cv2.INTER_AREA);f[...,:3]/=np.maximum(f[...,3:]/255,.02);return f.clip(0,255).astype(np.uint8)
def bulan_gelap(fr,x,y,r,abu=0):      # siluet; abu = cahaya pantulan Bumi
    x0,x1,y0,y1=max(0,int(x-r-3)),min(W,int(x+r+4)),max(0,int(y-r-3)),min(H,int(y+r+4))
    if x1<=x0 or y1<=y0:return
    d=np.hypot(xx[y0:y1,x0:x1]+.5-x,yy[y0:y1,x0:x1]+.5-y);a=np.clip(r-d+.5,0,1)[...,None];c=np.array([7,8,13],np.float32)
    if abu>0:
        s=2*r/BL.shape[0];im=cv2.warpAffine(mip(True,2),np.float32([[2*s,0,x-r-x0],[0,2*s,y-r-y0]]),(x1-x0,y1-y0))[...,:3].astype(np.float32);c=c+im*np.array([.15,.17,.22])*abu
    fr[y0:y1,x0:x1]=(fr[y0:y1,x0:x1]*(1-a)+c*a).clip(0,255).astype(np.uint8)
def korona(fr,x,y,r,a,t):
    if a<=0:return
    s=r/300*(1+.006*math.sin(t*1.3));M=cv2.getRotationMatrix2D((1100,1100),1.2*math.sin(t*.35),s);M[0,2]+=x-1100;M[1,2]+=y-1100
    k=cv2.warpAffine(KO,M,(W,H),flags=cv2.INTER_LINEAR);cv2.add(fr,cv2.convertScaleAbs(k,alpha=a),fr)
@lru_cache(None)
def KIL():
    n=900;v,u=np.mgrid[0:n,0:n].astype(np.float32)-n/2+.5;d=np.hypot(u,v);I=1.5*np.exp(-(d/17)**2)+.8*np.exp(-d/34)+.25*np.exp(-d/110)
    for a in(0,math.pi/2,math.pi/4,-math.pi/4):
        p=u*math.cos(a)+v*math.sin(a);q=-u*math.sin(a)+v*math.cos(a);k=1 if a in(0,math.pi/2) else .4;I+=.75*k*np.exp(-np.abs(q)/2.6)*np.exp(-np.abs(p)/(120*k+20))
    I*=np.clip((440-d)/150,0,1);return (np.clip(np.stack([I,I*.96,I*.86],-1),0,1)*255).astype(np.uint8)
def kilat(fr,x,y,a,s=1):
    if a<=.01:return
    M=np.float32([[s,0,x-450*s],[0,s,y-450*s]]);cv2.add(fr,cv2.convertScaleAbs(cv2.warpAffine(KIL(),M,(W,H)),alpha=min(a,1.6)),fr)
_q=random.Random(4);BT=[(_q.random()*W,_q.random()*1500,_q.random(),_q.random()*7) for _ in range(420)]
def bintang(fr,a,t):
    for x,y,b,f in BT:
        v=a*(.25+.75*b**5)*(.75+.25*math.sin(t*2+f))
        if v>.03:cv2.circle(fr,(int(x*8),int(y*8)),int(8*(.7+1.5*b**6)),tuple(int(255*v*c) for c in(.9,.95,1)),-1,cv2.LINE_AA,3)
# ---------- pemandangan (cairo)
def kanvas(f,h=H):
    s=C.ImageSurface(C.FORMAT_ARGB32,W,h);x=C.Context(s);f(x);b=np.frombuffer(s.get_data(),np.uint8).reshape(h,W,4)[...,[2,1,0,3]].astype(np.float32);a=np.maximum(b[...,3:]/255,1e-3);b[...,:3]/=a;return b.clip(0,255).astype(np.uint8)
def bukit(x,y0,amp,f,ph,c):
    x.new_path();x.move_to(0,H)
    for i in range(0,W+10,10):x.line_to(i,y0+amp*math.sin(i*f+ph)+amp*.4*math.sin(i*f*2.7+ph*2))
    x.line_to(W,H);x.close_path();x.set_source_rgb(*c);x.fill()
def tinggi(i,y0,amp,f,ph):return y0+amp*math.sin(i*f+ph)+amp*.4*math.sin(i*f*2.7+ph*2)
@lru_cache(None)
def LANS(orang):
    def f(x):
        bukit(x,1410,38,.006,1.0,(.085,.10,.17));bukit(x,1500,30,.0085,3.2,(.05,.06,.11));bukit(x,1590,26,.005,.4,(.018,.022,.04))
        r=random.Random(3);x.set_source_rgb(.05,.06,.11)
        for i in range(30):
            a=r.random()*W;h=r.uniform(26,52);y=tinggi(a,1500,30,.0085,3.2)+6;x.new_path();x.move_to(a,y-h);x.line_to(a-h*.26,y);x.line_to(a+h*.26,y);x.close_path();x.fill()
        if orang:
            P=[(250,1.0),(336,.94),(430,.58),(610,1.05),(700,.9),(812,.62),(872,.98)];T=(.004,.005,.012)
            for i,(a,s) in enumerate(P):
                y=tinggi(a,1590,26,.005,.4)+5;h=150*s;x.set_source_rgb(*T);x.set_line_cap(C.LINE_CAP_ROUND)
                x.set_line_width(17*s)
                for d in(-9,9):x.move_to(a+d*s,y-h*.45);x.line_to(a+d*1.35*s,y);x.stroke()
                x.new_path();x.move_to(a-21*s,y-h*.79);x.curve_to(a-25*s,y-h*.5,a-20*s,y-h*.4,a-17*s,y-h*.36);x.line_to(a+17*s,y-h*.36);x.curve_to(a+20*s,y-h*.4,a+25*s,y-h*.5,a+21*s,y-h*.79);x.curve_to(a+12*s,y-h*.86,a-12*s,y-h*.86,a-21*s,y-h*.79);x.fill()
                x.new_path();x.arc(a,y-h*.95,15.5*s,0,7);x.fill();x.set_line_width(10*s)
                if i in(1,5):x.move_to(a+17*s,y-h*.76);x.line_to(a+34*s,y-h*.92);x.line_to(a+46*s,y-h*1.13);x.stroke()     # menunjuk ke langit
                else:x.move_to(a+19*s,y-h*.75);x.line_to(a+25*s,y-h*.42);x.stroke()
                x.move_to(a-19*s,y-h*.75);x.line_to(a-25*s,y-h*.42);x.stroke()
    return kanvas(f)
gy=np.linspace(0,1,H,dtype=np.float32)[:,None,None]
def langit(sisa):                      # sisa cahaya 0..1 -> gradasi senja
    y=gy*H;a=np.exp(-((y-1440)/170)**2)*np.array([255,120,45])*(.40+.12*sisa)+np.exp(-((y-1300)/420)**2)*np.array([60,62,120])*(.42+.3*sisa)+np.array([16,24,58])*(.35+.75*sisa)
    return a
def adegan_gerhana(t,sx,sy,Rs,mx,my,rm,lans=0,orang=0,abu=.5,dy=0,kil=1,ts_=None):
    dx,dyy=mx-sx,my-sy;d=math.hypot(dx,dyy);tip=d+Rs-rm                   # tip>0: tepi Matahari masih menyembul
    tot=e((3-tip)/9);sisa=min(1,max(0,tip)/(2*Rs));cinc=rm<Rs-2 and d<Rs-rm
    if tot<1:
        fr=matahari2(ts_ if ts_ is not None else t,sx,sy,Rs,(1-tot)*(.35+.65*min(1,sisa*2.2+(.55 if cinc else 0))))
    else:fr=np.zeros((H,W,3),np.uint8);fr[:]=(3,4,10);bintang(fr,.9*tot,t)
    if lans>0:
        g=langit(.25+.75*sisa if not cinc else .5)*lans;g=(g*(1-np.clip(Rs+.5-np.hypot(xx+.5-sx,yy+.5-sy),0,1)[...,None])).clip(0,255).astype(np.uint8);fr=cv2.add(fr,g)
    if tot<1 and tot>0:korona(fr,mx,my,rm,.9*tot,t)
    bulan_gelap(fr,mx,my,rm,abu*(1-.6*tot))
    if tot>=1:korona(fr,mx,my,rm,1,t)
    if kil and not cinc and tip<30 and tip>-4 and d>.5:
        k=math.exp(-((tip-7)/9)**2);kilat(fr,mx-dx/d*(rm+1),my-dyy/d*(rm+1),1.6*k,2.0)
    if lans>0:
        if orang<1:blit(fr,LANS(0),W/2,H/2+dy+(1-lans)*500,1)
        if orang>0:blit(fr,LANS(1),W/2,H/2+dy+(1-lans)*500,orang)
    return fr
# ---------- teks
def big(fr,s,y,a,sz=88,c=WHITE,bg=0):blit(fr,spr(s,sz,c,bg=bg),CX,y,a)
AMAN='JANGAN LIHAT MATAHARI LANGSUNG TANPA KACAMATA GERHANA'
def info(fr,t):
    for a,b,s in((-1,6.1,AMAN),(6.6,10.8,'UKURAN SESUAI SKALA • SUMBER: NASA'),(12.1,23.9,'ILUSTRASI • JARAK TIDAK BERSKALA • SUMBER: NASA'),(24.5,29.0,'ILUSTRASI'),(29.5,45.2,AMAN),(45.9,51.0,'ILUSTRASI • JARAK TIDAK BERSKALA • SUMBER: NASA'),(51.6,56.2,'ILUSTRASI • PERKIRAAN NASA'),(56.8,99,AMAN)):
        v=win(t,a,b,.25)
        if v>0:src(fr,s,v)
def sasar(fr,t,x,y,r,a,nama=None,t0=None):
    if a<=0:return
    if t0 is not None and t-t0<.8:q=e((t-t0)/.7);r2=r+260*(1-q);ell(fr,x,y,r2,r2,GOLD,7,a*(.3+.7*q))
    else:
        ell(fr,x,y,r,r,(0,0,0),14,a*.5);ell(fr,x,y,r,r,GOLD,6,a);k=(t%1.1)/1.1;ell(fr,x,y,r+60*k,r+60*k,GOLD,4,a*(1-k)*.8)
    if nama:blit(fr,spr(nama,42,GOLD),x,y-r-34,a)
# ---------- kota dan jempol (adegan 4)
@lru_cache(None)
def KOTA():
    def f(x):
        g=C.LinearGradient(0,0,0,1500)
        for p,c in((0,(.10,.13,.34)),(.45,(.38,.27,.52)),(.72,(.93,.47,.38)),(1,(1,.75,.42))):g.add_color_stop_rgb(p,*c)
        x.set_source(g);x.paint();r=random.Random(8)
        for y0,c,n,h0,h1 in((1180,(.42,.27,.46),17,90,230),(1290,(.24,.17,.36),13,130,300)):
            for i in range(n):
                b=r.uniform(60,110);a=i*W/(n-1)-b/2;h=r.uniform(h0,h1)
                if abs(a+b/2-540)<150 and c[0]<.3:h*=.45
                x.set_source_rgb(*c);x.rectangle(a,y0-h,b,H);x.fill()
        x.set_source_rgb(.13,.10,.25);x.rectangle(468,600,144,760);x.fill();x.rectangle(500,560,80,45);x.fill();x.rectangle(536,480,8,85);x.fill()   # gedung tujuan
        for j in range(17):
            for i in range(5):
                v=r.random()>.25;x.set_source_rgb(*((1,.84,.45) if v else (.25,.2,.4)));x.rectangle(481+i*25,622+j*40,16,24);x.fill()
        bukit(x,1330,14,.006,1,(.09,.075,.18))
    return kanvas(f)
@lru_cache(None)
def TANGAN():
    def f(x):
        ku=(.93,.68,.50);bay=(.78,.50,.36);tr=(.99,.80,.64)
        def rr(a,b,c,d,r):x.new_path();x.arc(a+r,b+r,r,math.pi,1.5*math.pi);x.arc(a+c-r,b+r,r,-.5*math.pi,0);x.arc(a+c-r,b+d-r,r,0,.5*math.pi);x.arc(a+r,b+d-r,r,.5*math.pi,math.pi);x.close_path()
        rr(395,1300,320,700,40);x.set_source_rgb(.16,.34,.62);x.fill();rr(380,1290,350,64,26);x.set_source_rgb(.24,.46,.78);x.fill()      # lengan baju
        rr(352,930,392,390,120);x.set_source_rgb(*ku);x.fill()                                                                      # kepalan
        x.new_path();x.move_to(447,1080);x.curve_to(430,900,446,760,452,640);x.curve_to(456,545,628,545,632,640);x.curve_to(640,790,668,880,690,1010);x.curve_to(690,1110,470,1130,447,1080);x.close_path();x.set_source_rgb(*ku);x.fill()
        x.new_path();x.move_to(606,600);x.curve_to(640,700,628,840,690,1010);x.curve_to(650,960,600,860,596,740);x.close_path();x.set_source_rgba(*bay,.45);x.fill()
        rr(490,588,104,130,48);x.set_source_rgb(1,.88,.80);x.fill();rr(497,592,90,60,40);x.set_source_rgb(1,.95,.90);x.fill()                   # kuku
        x.set_line_width(5);x.set_line_cap(C.LINE_CAP_ROUND);x.set_source_rgba(*bay,.8)
        for y in(800,822):x.move_to(478,y);x.curve_to(520,y+12,570,y+12,606,y);x.stroke()
        for i in range(4):
            y=1010+i*74;rr(338,y,250-i*12,72,35);x.set_source_rgb(*(tr if i==0 else ku));x.fill_preserve();x.set_source_rgba(*bay,.75);x.set_line_width(4);x.stroke()
    return kanvas(f)
@lru_cache(None)
def PENGGARIS():
    def f(x):
        x.set_source_rgb(.97,.80,.36);x.rectangle(100,930,880,170);x.fill();x.set_source_rgb(.86,.64,.22);x.rectangle(100,1084,880,16);x.fill();x.set_source_rgb(.16,.11,.05);x.set_line_width(4)
        for i in range(43):
            a=130+i*20;x.move_to(a,930);x.line_to(a,930+(72 if i%10==0 else 50 if i%5==0 else 30));x.stroke()
    im=kanvas(f)
    for i in range(5):blit4(im,spr0_(str(i),44),130+i*200,1040)
    return im
@lru_cache(None)
def spr0_(s,z):
    f=P(z);im=Image.new('RGBA',(int(f.getlength(s))+8,int(z*1.5)),(0,0,0,0));ImageDraw.Draw(im).text((4,z*.75),s,font=f,anchor='lm',fill=(40,28,12,255));return np.array(im)
def blit4(dst,im,x,y):
    h,w_=im.shape[:2];a,b=int(x-w_/2),int(y-h/2);al=im[...,3:]/255.;dst[b:b+h,a:a+w_,:3]=(dst[b:b+h,a:a+w_,:3]*(1-al)+im[...,:3]*al).astype(np.uint8)
def geser_vertikal(im,dy):return cv2.warpAffine(im,np.float32([[1,0,0],[0,1,dy]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
# ---------- adegan
TK=w('ternyata');JAUH=w('hampir')
RG=300;SY=690                            # Matahari di pemandangan
rT=RG*.548/.533;rC=RG*.490/.533          # Bulan dekat dan jauh, skala sudut asli
def pembuka(t,off=0):                     # frame 0 = sebagian; menutup pada kata "menutup Matahari"
    q=e((t-2.9)/1.75);d=(1-q)*250-3*e((t-4.6)/1.6);a=-.72
    Rs=425;rm=437;return (540,790,Rs,540+math.cos(a)*d,790+math.sin(a)*d,rm)
def frame(t):
    S=t*.6+10
    if t<6.2:
        k=pembuka(t);fr=adegan_gerhana(t,*k,abu=.95,ts_=S)
        sasar(fr,t,k[3],k[4],k[5]+16,win(t,-1,2.6,.4)*.9,t0=0);blit(fr,spr('BULAN',64,GOLD),k[3],k[4]-40,1-e((t-2.4)/.4))
        big(fr,'BULAN KECIL, KOK BISA?',236,1-e((t-5.7)/.4),76)
    elif t<11.35:                         # Bulan menyusut ke ukuran aslinya
        q=e((t-6.2)/1.5);R_=425+45*q;r=math.exp(math.log(437)*(1-q)+math.log(470/400.4)*q);mx,my=540+(EX-540)*q,790+(EY-790)*q;sy=790+10*q
        fr=matahari2(S,540,sy,R_,e((t-6.2)/.6))
        if q<.02:korona(fr,mx,my,r,1-q*50,t)
        if r>14:bulan_gelap(fr,mx,my,r,.95)
        else:cv2.circle(fr,(int(mx*16),int(my*16)),max(16,int(r*16)),(235,235,240),-1,cv2.LINE_AA,4)
        z=e((t-10.75)/.6)
        sasar(fr,t,mx,my,30,e((t-7.6)/.3)*(1-z),'BULAN')
        L=e((t-8.2)/1.55);c=int(round(1+399*L));v=win(t,8.2,10.75,.25)
        if v>0:
            o=fr.copy();x1=70+940*L;cv2.rectangle(o,(64,787),(int(x1)+6,813),(6,8,18),-1);line(o,70,800,x1,800,GOLD,7)
            for a in(70,x1):line(o,a,772,a,828,GOLD,7)
            cv2.addWeighted(o,v,fr,1-v,0,fr);blit(fr,spr(f'±{c}×',170,GOLD),CX,610,v);blit(fr,spr('LEBIH LEBAR',62,WHITE),CX,900,v)
        if z>0:                           # menukik ke titik Bulan
            s=1+7*z*z;x,y=EX+(330-EX)*z,EY+(760-EY)*z;fr=cv2.warpAffine(fr,np.float32([[s,0,x-s*EX],[0,s,y-s*EY]]),(W,H),borderMode=cv2.BORDER_REPLICATE);fr=cv2.convertScaleAbs(fr,alpha=1-z)
    elif t<23.95:                         # Matahari ditarik menjauh
        q=e((t-12.5)/5.0);R_=math.exp(math.log(2300)*(1-q)+math.log(154)*q);sx=750+(R_-154)*.93;sy=760+(R_-154)*.40
        fr=matahari2(S,sx,sy,R_,min(1,.35+q))
        if t<11.95:fr=cv2.convertScaleAbs(fr,alpha=e((t-11.35)/.6))
        if q>0 and q<1:                   # garis laju
            v=math.sin(math.pi*min(1,max(0,(t-12.5)/5.0)));r=random.Random(2);o=np.zeros_like(fr)
            for _ in range(70):
                a=r.random()*6.283;p=(r.random()+(t-12.5)*.5)%1;d=1100*(1-p)**1.6+40;l=90*v*(1-p)+4;cv2.line(o,(int(750+d*math.cos(a)),int(760+d*math.sin(a))),(int(750+(d+l)*math.cos(a)),int(760+(d+l)*math.sin(a))),(110,130,170),2,cv2.LINE_AA)
            fr=cv2.addWeighted(fr,1,o,v*.8,0)
        m=e((t-11.35)/.5);tempel(fr,BL,330,760,150*(.55+.45*m),m);blit(fr,spr('BULAN',46,WHITE),330,575,e((t-12.1)/.3));blit(fr,spr('MATAHARI',46,GOLD),750,575,e((t-17.3)/.4))
        c=int(round(1+388*e((t-14.6)/2.8)));v=win(t,14.6,19.9,.3);blit(fr,rumus('BUMI → MATAHARI',34,WHITE),CX,985,0)
        blit(fr,spr(f'±{c}×',150,GOLD,bg=170),CX,1060,v);blit(fr,spr('LEBIH JAUH',50,WHITE),CX,1158,v)
        v=win(t,20.4,23.7,.35)
        if v>0:
            L=e((t-20.4)/.9);o=fr.copy()
            for y in(605,915):
                for i in range(0,int(860*L),28):line(o,110+i,y,110+i+15,y,WHITE,4)
            cv2.addWeighted(o,v,fr,1-v,0,fr);blit(fr,spr('TAMPAK HAMPIR SAMA BESAR',62,GOLD),CX,1050,win(t,21.0,23.7,.3))
        fr=cv2.convertScaleAbs(fr,alpha=1-e((t-23.55)/.4)) if t>23.55 else fr
    elif t<29.6:                          # jempol menutup gedung
        fr=KOTA()[...,:3].copy();z=1+.05*e((t-24)/5);fr=cv2.warpAffine(fr,np.float32([[z,0,540-z*540],[0,z,800-z*800]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
        sasar(fr,t,540,760,150,win(t,24.5,26.7,.3),'GEDUNG',24.4)
        q=e((t-25.3)/1.75);y=1500*(1-q)+8*math.sin(t*2.2)*q-95;blit(fr,geser_vertikal(TANGAN(),y),W/2,H/2)
        big(fr,'KETUTUP!',236,win(t,27.55,29.1,.2),100,GOLD)
        k=1-e((t-23.95)/.4)
        if k>0:fr=cv2.convertScaleAbs(fr,alpha=1-k)
        z=e((t-28.9)/.7)
        if z>0:fr=cv2.addWeighted(langitgerhana(29.6),z,fr,1-z,0)
    elif t<45.55:fr=langitgerhana(t)
    elif t<51.55:                         # Bulan menjauh 3,8 cm
        fr=BG.copy();bintang(fr,.8,t);a=e((t-45.55)/.4);d=e((t-46.6)/2.4);mx=720+110*d
        for i in range(0,int(mx-440),26):line(fr,400+i,690,400+i+13,690,(150,160,190),3)
        tempel(fr,BM,250,690,140);tempel(fr,BL,mx,690,44)
        blit(fr,spr('BUMI',40,WHITE),250,512);blit(fr,spr('BULAN',40,WHITE),mx,612)
        o=fr.copy();line(o,mx+62,690,mx+62+80*d,690,GOLD,8)
        if d>.1:line(o,mx+62+80*d,690,mx+40+80*d,672,GOLD,8);line(o,mx+62+80*d,690,mx+40+80*d,708,GOLD,8)
        fr=o;p=e((t-46.9)/.5);blit(fr,geser_vertikal(PENGGARIS(),(1-p)*60),W/2,H/2,p);L=3.8*e((t-47.4)/1.3)
        if L>0:line(fr,130,908,130+200*L,908,(230,60,50),14);cv2.circle(fr,(int(130+200*L),908),15,(230,60,50),-1,cv2.LINE_AA)
        big(fr,'3,8 CM PER TAHUN',845,win(t,47.6,51.2,.3),66,GOLD);fr=cv2.convertScaleAbs(fr,alpha=1-e((t-51.2)/.35))
        if a<1:fr=cv2.addWeighted(langitgerhana(45.54),1-a,fr,a,0)
    else:fr=langitgerhana(t)
    # kilatan putih saat kembali ke masa kini
    sub(fr,t);info(fr,t);return fr
def langitgerhana(t):
    S=t*.6-10
    if t<45.6:
        # 29,1-32,3 Bulan naik dari bawah seperti jempol; 33,3-35,6 jarak berubah-ubah; dekat = total; jauh = cincin
        jr=.5+.5*math.sin((t-33.3)/2.2*2*math.pi) if 33.3<t<35.5 else .5
        r=(rC+(rT-rC)*(.5+(jr-.5)*e((t-33.3)/.3)*(1-e((t-35.2)/.3))));r=r+(rT-r)*e((t-35.9)/.9);r=r+(rC-r)*e((t-39.9)/1.3)
        q=e((t-29.4)/2.6);d=640*(1-q)+150;d=d*(1-e((t-36.4)/1.75))
        if t>39.8:d=38*math.sin(math.pi*min(1,max(0,(t-39.85)/2.9)))
        a=math.pi/2-.25*(1-q)+.98*e((t-33.3)/2.9) if t<39.8 else -.6
        fr=adegan_gerhana(t,540,SY,RG,540+math.cos(a)*d,SY+math.sin(a)*d,r,1,0,.55,ts_=S)
        v=win(t,33.4,45.2,.3)
        if v>0:                           # penggeser jarak Bulan
            o=fr.copy();cv2.rectangle(o,(150,1100),(930,1180),(6,8,18),-1);line(o,250,1140,860,1140,(150,160,190),5);cv2.addWeighted(o,v*.85,fr,1-v*.85,0,fr);tempel(fr,BM,200,1140,34,v)
            u=(rT-r)/(rT-rC);tempel(fr,BL,380+430*u,1140,19,v);blit(fr,spr('DEKAT',30,WHITE),380,1080,v*(1-.55*u));blit(fr,spr('JAUH',30,WHITE),810,1080,v*(.45+.55*u))
        big(fr,'GERHANA TOTAL',236,win(t,38.0,40.0,.25),92);big(fr,'CINCIN API',236,win(t,42.6,45.2,.25),112,GOLD)
        return fr
    if t<56.55:                           # ratusan juta tahun lagi
        q=e((t-52.0)/3.2);r=rT+(RG*.905-rT)*q;d=0.01
        fr=adegan_gerhana(t,540,SY,RG,540,SY,r,1,0,.4,ts_=S);v=win(t,51.8,56.1,.3)
        blit(fr,spr('RATUSAN JUTA TAHUN LAGI',62,WHITE),CX,236,v);big(fr,'TINGGAL CINCIN',1110,win(t,54.7,56.1,.25),88,GOLD)
        g=1-e((t-51.55)/.4);fr=cv2.convertScaleAbs(fr,alpha=1-g) if g>0 else fr
        z=e((t-56.2)/.35)
        if z>0:fr=cv2.addWeighted(langitgerhana(56.6),z,fr,1-z,0)
        return fr
    # masa kini: orang menonton, lalu kamera naik ke gambar pembuka
    z=e((t-61.2)/2.3);k0=pembuka(0);R_=RG+(k0[2]-RG)*z;sy=SY+(k0[1]-SY)*z;r=rT/RG*R_;r=r+(k0[5]-r)*z
    q=e((t-60.6)/2.6);dx,dy_=(k0[3]-540)*q,(k0[4]-790)*q
    fr=adegan_gerhana(t,540,sy,R_,540+dx,sy+dy_,r,1-z,1,.5+.45*z,dy=0,ts_=(t-ND)*.6+10)
    big(fr,'PERNAH LIHAT GERHANA?',236,win(t,59.0,62.7,.3),70);big(fr,'BULAN KECIL, KOK BISA?',236,e((t-63.1)/.5),76);blit(fr,spr('BULAN',64,GOLD),k0[3],k0[4]-40,e((t-63.2)/.5))
    return fr
if __name__=='__main__':
    if sys.argv[1]=='cek':
        T=[float(v) for v in sys.argv[2:]];im=[cv2.resize(frame(t)[60:1760],(243,382),interpolation=cv2.INTER_AREA) for t in T];im+=[im[0]*0]*(-len(im)%8)
        Image.fromarray(np.vstack([np.hstack(im[i:i+8]) for i in range(0,len(im),8)])).save('ger/cek.png')
    elif sys.argv[1]=='teks':
        for c in CHG:print(round(c[0],2),c[2])
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-threads','1','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(frame(n/60).tobytes())
        p.stdin.close();p.wait()
