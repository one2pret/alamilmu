import sys,os,json,subprocess,random
D_=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,D_);sys.path.insert(0,D_+'/ger')
import film as G
from film import np,cv2,math,Image,lru_cache,e,win,W,H,CX,GOLD,WHITE,spr,blit,line,ell,src,big,sasar,kanvas,bukit,LANS,bintang,C
ND=57.6;KG=json.load(open('bm/kata.json'));ORG=(255,150,84);BIRU=(150,205,255)
# ---------- subtitle: pecah di jeda napas
PAKSA={('Itu',4),('Padahal',9),('tiga',11),('lebih',12),('sampai',16),('cuma',18),('Kalau',20),('hampir',21),('yang',25),('itu',26),('sudah',31),('soalnya',34),('keluar',38),('terus',40),('geser',43),('sampai',45),('itu',50),('cerita',54)}
ch=[];cur=[]
def fl():
    global cur
    if cur:ch.append((cur[0][2],cur[-1][3],' '.join(q[1] for q in cur),[q[2] for q in cur],0));cur=[]
for q in KG:
    if cur and ((q[1],int(q[2])) in PAKSA or cur[0][0]!=q[0] or cur[-1][1][-1] in '.?'):fl()
    cur.append(q)
fl();G.CHG[:]=ch
# ---------- bahan
def baca(f):
    im=cv2.cvtColor(cv2.imread('bm/'+f,-1),cv2.COLOR_BGRA2RGBA);k=im[...,3:]/255.;im=im.astype(np.float32);im[...,:3]*=k;return im
TX={k:baca(k+'.png') for k in('bulan1','bulan2','mars')};b=cv2.cvtColor(cv2.imread('ger/bumi.png',-1),cv2.COLOR_BGRA2RGBA).astype(np.float32);b[...,:3]*=b[...,3:]/255;TX['bumi']=b
@lru_cache(None)
def mp(k,s):
    im=TX[k];n=max(8,im.shape[0]//s);return cv2.resize(im,(n,n),interpolation=cv2.INTER_AREA)
def bola(fr,k,x,y,r,a=1):              # Bulan: sisi gelap mengikuti warna langit, bintang di belakangnya tertutup
    if a<=.003 or r<.4:return
    n0=TX[k].shape[0];s=2*r/n0;im=mp(k,max(1,int(.9/s)));s=2*r/im.shape[0]
    x0,x1,y0,y1=max(0,int(x-r-3)),min(W,int(x+r+4)),max(0,int(y-r-3)),min(H,int(y+r+4))
    if x1<=x0 or y1<=y0:return
    o=cv2.warpAffine(im,np.float32([[s,0,x-r-x0],[0,s,y-r-y0]]),(x1-x0,y1-y0),flags=cv2.INTER_LINEAR);al=o[...,3:]/255*a;b=fr[y0:y1,x0:x1].astype(np.float32)
    if k[:2]=='bu' and k!='bumi':
        g=cv2.blur(b,(31,31))*.82;c=np.maximum(g*o[...,3:]/255,o[...,:3]);b=b*(1-al)+c*a
    else:b=b*(1-al)+o[...,:3]*a
    fr[y0:y1,x0:x1]=b.clip(0,255).astype(np.uint8)
@lru_cache(None)
def SIN(c,inti):                       # sinar titik terang
    n=400;v,u=np.mgrid[0:n,0:n].astype(np.float32)-n/2+.5;d=np.hypot(u,v);I=.55*np.exp(-d/16)+.20*np.exp(-d/52);k=np.clip((inti+1-d)/2,0,1)
    im=I[...,None]*np.array((255,110,30) if c==ORG else c)/255*np.clip((200-d)/60,0,1)[...,None];im=im+(k[...,None] if c!=ORG else 0);return (im.clip(0,1)*255).astype(np.uint8)
@lru_cache(None)
def INTI(inti):                        # cakram kecil jingga, supaya Mars tidak tampak putih
    n=400;v,u=np.mgrid[0:n,0:n].astype(np.float32)-n/2+.5;d=np.hypot(u,v);al=np.clip((inti+4-d)/3,0,1);c=np.array([255,132,48])+(np.array([255,196,120])-np.array([255,132,48]))*np.exp(-(d/(inti*.55))**2)[...,None];return np.dstack([c,al*255]).astype(np.uint8)
def titik(fr,x,y,c=ORG,s=1,a=1,inti=9):
    if a>.01:cv2.add(fr,cv2.convertScaleAbs(cv2.warpAffine(SIN(c,inti),np.float32([[s,0,x-200*s],[0,s,y-200*s]]),(W,H)),alpha=a),fr)
    if c==ORG and inti and a>.01:
        m=60;im=cv2.warpAffine(INTI(inti),np.float32([[s,0,m/2+(x-math.floor(x))-200*s],[0,s,m/2+(y-math.floor(y))-200*s]]),(m,m));blit(fr,im,math.floor(x),math.floor(y),a)
def halo(fr,x,y,r,a):                  # pendar Bulan
    if a>.01:cv2.add(fr,cv2.convertScaleAbs(cv2.warpAffine(HAL(),np.float32([[r/60,0,x-300*r/60],[0,r/60,y-300*r/60]]),(W,H)),alpha=a),fr)
@lru_cache(None)
def HAL():
    n=600;v,u=np.mgrid[0:n,0:n].astype(np.float32)-n/2+.5;d=np.hypot(u,v);I=(.34*np.exp(-np.clip(d-50,0,None)/42)+.10*np.exp(-d/110))*np.clip((300-d)/120,0,1);return (I[...,None]*np.array([170,195,255])).astype(np.uint8)
yy=np.linspace(0,H-1,H,dtype=np.float32)[:,None]
def gr(P):return np.repeat(np.stack([np.interp(yy,[p for p,_ in P],[c[i] for _,c in P]) for i in range(3)],-1),W,1)
LG=gr([(0,(9,16,46)),(700,(18,34,82)),(1250,(44,66,122)),(1560,(92,96,140)),(H,(92,96,140))]);GEL=LG.clip(0,255).astype(np.uint8)
AK=gr([(0,(6,9,24)),(900,(10,16,40)),(H,(5,7,18))]).astype(np.uint8)     # ruang angkasa
def langit(t,dy=0,lans=1,orang=1):
    fr=GEL.copy();bintang(fr,.85,t)
    if lans>0:blit(fr,LANS(orang),W/2,H/2+dy,lans)
    return fr
def ruang(t):fr=AK.copy();bintang(fr,.55,t);return fr
def mix(a,b,q):return b if q>=1 else a if q<=0 else cv2.addWeighted(b,q,a,1-q,0)
def tulis(fr,s,x,y,a,z=44,c=WHITE):blit(fr,spr(s,z,c),x,y,a)
# ---------- adegan
MX,MY,BX,BY,BR=275,700,745,735,165      # Mars dan Bulan di adegan 1
def pembuka(t,ttl=1):
    fr=langit(t,60);halo(fr,BX,BY,BR,1);bola(fr,'bulan1',BX,BY,BR);titik(fr,MX,MY,s=1.05+.05*math.sin(t*3));return fr
def zoomke(fr,x,y,s,tx,ty):return cv2.warpAffine(fr,np.float32([[s,0,tx-s*x],[0,s,ty-s*y]]),(W,H),borderMode=cv2.BORDER_REPLICATE)
def bolamars(t,r,redup=0):
    fr=ruang(t);halo_=cv2.convertScaleAbs(cv2.warpAffine(SIN(ORG,0),np.float32([[r/70,0,540-200*r/70],[0,r/70,790-200*r/70]]),(W,H)),alpha=.5);cv2.add(fr,halo_,fr);bola(fr,'mars',540,790,r);return fr
def s1(t):
    q=e((t-4.7)/1.25)
    fr=pembuka(t)
    if q<=0:
        sasar(fr,t,MX,MY,52,win(t,-1,4.5,.3),t0=0);big(fr,'TITIK ORANYE ITU APA?',236,1-e((t-4.4)/.3),74);return fr
    s=math.exp(math.log(16)*q);x,y=MX+(540-MX)*q,MY+(790-MY)*q;fr=zoomke(fr,MX,MY,s,x,y);r=9*math.exp(math.log(400/9)*q)
    fr=mix(fr,bolamars(t,r+6*(t-5)),e((q-.55)/.35));big(fr,'INI MARS',236,win(t,5.4,7.0,.25),112,ORG);return fr
def s2a(t):                            # kembali ke langit: kelihatannya tetanggaan
    fr=pembuka(t);v=win(t,8.0,9.7,.3);L=e((t-8.1)/.8);x0,x1=MX+60,BX-BR-20
    for i in range(0,int((x1-x0)*L),30):line(fr,x0+i,MY+4,x0+i+16,MY+4,WHITE,5)
    tulis(fr,'MARS',MX,MY-85,1,46,ORG);tulis(fr,'BULAN',BX,BY-BR-50,1,46);big(fr,'TETANGGAAN?',236,v,96);return fr
XB=165
def s2b(t):                            # skala jarak lurus: Bumi-Bulan melebar keluar sampai Mars masuk bingkai
    z=e((t-10.5)/3.0);px=math.exp(math.log(600)*(1-z)+math.log(760/370)*z);fr=ruang(t);y=760
    xm=XB+370*px;xe=min(W,xm);line(fr,XB,y,xe,y,(120,140,190),4)
    if px>5:
        a=min(1,(px-5)/10)
        for k in range(1,int(W/px)+1):
            o=fr if a>=1 else fr.copy();line(o,XB+k*px,y-16,XB+k*px,y+16,(190,205,240),4)
            if a<1:cv2.addWeighted(o,a,fr,1-a,0,fr)
    rb=34+66*(1-z)**2;bola(fr,'bumi',XB,y,rb);rl=8+44*(1-z)**2;xb=XB+max(px,0)
    if px>rb*.9:bola(fr,'bulan1',xb,y,rl);tulis(fr,'BULAN',xb,y-rl-44,min(1,(px-rb*.9)/60)*e((t-9.9)/.3),40)
    tulis(fr,'BUMI',XB,y+rb+48,1,40,BIRU)
    if xm<W+80:titik(fr,xm,y,s=1.1);tulis(fr,'MARS',min(xm,955),y-75,e((W-xm)/80),46,ORG)
    n=int(round(min(370,(W-XB)/px)));v=win(t,11.0,15.2,.3);blit(fr,spr(f'±{n if n<370 else 370}×',170,GOLD),CX,560,v);blit(fr,spr('LEBIH JAUH',62,WHITE),CX,960,win(t,12.5,15.2,.3))
    return fr
def bumi_cahaya(fr,y,xs,p,a,col):      # pulsa cahaya merambat ke Bumi
    if a<=0:return
    x=xs+(XB+62-xs)*p;o=fr.copy();line(o,xs,y,x,y,tuple(int(c*.55) for c in col),5);cv2.addWeighted(o,a,fr,1-a,0,fr)
    if p<1:titik(fr,x,y,(255,240,200),.9,a)
def s3a(t):
    fr=ruang(t);y1,y2=640,960;p1=e((t-17.0)/.1)*min(1,max(0,(t-17.9)/1.26));p2=min(1,max(0,(t-20.95)/2.35))
    line(fr,XB,y1,890,y1,(50,62,100),3);line(fr,XB,y2,890,y2,(50,62,100),3)
    bumi_cahaya(fr,y1,850,p1,1 if t>17.9 else 0,(255,245,215));bumi_cahaya(fr,y2,850,p2,1 if t>20.95 else 0,ORG)
    for y in(y1,y2):bola(fr,'bumi',XB,y,62)
    bola(fr,'bulan1',890,y1,56);bola(fr,'mars',890,y2,64);tulis(fr,'BULAN',890,y1-96,1,38);tulis(fr,'MARS',890,y2-104,1,38,ORG)
    v=e((t-17.9)/.2);blit(fr,spr(f'{1.26*p1:.1f} DETIK'.replace('.',','),70,WHITE),CX,y1-75,v)
    m=7.8*p2;v=e((t-20.95)/.2);blit(fr,spr(f'{int(m)} MENIT {int(m%1*60):02d} DETIK' if p2<1 else 'HAMPIR 8 MENIT',62 if p2<1 else 64,GOLD),CX,y2-75,v)
    return fr
def s3b(t):
    fr=bolamars(t,330+7*(t-24.4))
    for k in range(4):
        u=((t-24.4)*.32+k/4)%1;ell(fr,540,790,360+u*620,360+u*620,(255,190,140),4,(1-u)**1.6*.45*e((t-24.6)/.6))
    big(fr,'MARS 8 MENIT LALU',236,win(t,26.7,29.6,.25),90,GOLD);return fr
def s4a(t):                            # letak malam ini; jarak sudut berskala (36 px per derajat)
    fr=GEL.copy();bintang(fr,.85,t);q=e((t-30.9)/2.6);X0,Y0,X1,Y1=451,620,790,956;mx,my=250,626
    p=lambda u:(X0+(X1-X0)*u,Y0+(Y1-Y0)*u)
    for k in range(5):
        u=k/5
        if q>u+.05:bola(fr,'bulan1',*p(u),58,.34 if k else .5)
    x,y=p(q);halo(fr,x,y,58,1);bola(fr,'bulan1' if q<.5 else 'bulan2',x,y,58);titik(fr,mx,my);tulis(fr,'MARS',mx,my-75,1,44,ORG)
    tulis(fr,'SEMALAM',X0+20,Y0-100,1,40);tulis(fr,'NANTI MALAM',X1-10,Y1+105,e((t-32.9)/.35),46,GOLD);return fr
def s4b(t):
    fr=ruang(t);cx,cy,R=540,800,330;o=fr.copy();cv2.circle(o,(cx,cy),R,(150,170,220),3,cv2.LINE_AA);cv2.addWeighted(o,.55,fr,.45,0,fr);a=-2.5-(t-33.9)*1.05
    for i in range(46):
        b=a+i*.03;k=(1-i/46);cv2.circle(fr,(int((cx+R*math.cos(b))*8),int((cy+R*math.sin(b))*8)),int(8*(1+7*k)),tuple(int(c*k*.5+10) for c in(230,230,255)),-1,cv2.LINE_AA,3)
    bola(fr,'bumi',cx,cy,150);bola(fr,'bulan1',cx+R*math.cos(a),cy+R*math.sin(a),52);big(fr,'BULAN TERUS BERGERAK',236,win(t,34.2,37.1,.25),74);return fr
LB,LM,LJ=(800,1010),(440,770),(248,506)  # Bulan, Mars, Jupiter pukul 01.00, 24 px per derajat
def panah(fr,a,b,q,al):
    if q<=0 or al<=0:return
    dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy);ux,uy=dx/l,dy/l;x0,y0=a[0]+ux*85,a[1]+uy*85;L=(l-85-62)*q;x1,y1=x0+ux*L,y0+uy*L;o=fr.copy()
    for c,w in(((0,0,0),17),(GOLD,9)):
        line(o,x0,y0,x1,y1,c,w)
        for s in(-1,1):line(o,x1,y1,x1-ux*30+s*uy*22,y1-uy*30-s*ux*22,c,w)
    cv2.addWeighted(o,al,fr,1-al,0,fr)
def s5(t):
    fr=langit(t,170);halo(fr,*LB,62,1);bola(fr,'bulan2',*LB,62);titik(fr,*LM,s=1.05);titik(fr,*LJ,c=(235,240,255),s=1.25,inti=11)
    big(fr,'JAM 1 MALAM, LIHAT KE TIMUR',236,win(t,39.7,52.1,.3),56)
    sasar(fr,t,*LB,84,win(t,43.0,45.2,.3),t0=43.0);tulis(fr,'BULAN',LB[0]+20,LB[1]-125,e((t-43.1)/.3),42)
    panah(fr,LB,LM,e((t-43.95)/1.2),win(t,43.9,51.9,.3));sasar(fr,t,*LM,50,win(t,45.8,57.0,.3),t0=45.8);tulis(fr,'MARS',LM[0]+125,LM[1]-30,e((t-46.2)/.3),50,ORG)
    panah(fr,LM,LJ,e((t-48.8)/.7),win(t,48.7,51.9,.3)*.8);sasar(fr,t,*LJ,50,win(t,48.2,51.9,.3),t0=48.2);tulis(fr,'JUPITER',LJ[0]+170,LJ[1]+4,e((t-50.1)/.3),48)
    big(fr,'KETEMU MARS?',236,win(t,53.9,56.9,.3),100,ORG);return fr
AD=[(s1,0,7.0),(s2a,7.0,9.75),(s2b,9.75,15.45),(s3a,15.45,24.4),(s3b,24.4,29.85),(s4a,29.85,33.9),(s4b,33.9,37.35),(s5,37.35,56.9)]
INF=[(-1,4.5,'BULAN DIPERBESAR • ILUSTRASI'),(5.6,6.9,'ILUSTRASI'),(7.3,9.6,'BULAN DIPERBESAR • ILUSTRASI'),(10.2,15.3,'JARAK SESUAI SKALA • UKURAN BENDA TIDAK'),(15.9,24.2,'JARAK TIDAK BERSKALA • WAKTU DIPERCEPAT UNTUK MARS'),(24.8,29.7,'ILUSTRASI'),(30.2,33.8,'BULAN DIPERBESAR • 28-30 DES 2026, JAM 1 MALAM'),(34.2,37.2,'ILUSTRASI • TIDAK BERSKALA'),(37.8,56.8,'BERLAKU MALAM 29-30 DES 2026 • BULAN DIPERBESAR'),(57.2,99,'BULAN DIPERBESAR • ILUSTRASI')]
def frame(t):
    X=.5
    for i,(f,a,b) in enumerate(AD):
        if a<=t<b or (i==len(AD)-1 and t>=b):
            fr=f(t)
            if i and t<a+X:fr=mix(AD[i-1][0](t),fr,e((t-a)/X))
            break
    if t>56.9:
        o=pembuka(t-ND);big(o,'TITIK ORANYE ITU APA?',236,1,74);fr=mix(fr,o,e((t-56.9)/.65))
    G.sub(fr,t)
    for a,b,s in INF:
        v=win(t,a,b,.25)
        if v>0:src(fr,s,v)
    return fr
if __name__=='__main__':
    if sys.argv[1]=='cek':
        im=[cv2.resize(frame(float(v))[60:1760],(243,382),interpolation=cv2.INTER_AREA) for v in sys.argv[2:]];im+=[im[0]*0]*(-len(im)%8)
        Image.fromarray(np.vstack([np.hstack(im[i:i+8]) for i in range(0,len(im),8)])).save('bm/cek.png')
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-threads','1','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(frame(n/60).tobytes())
        p.stdin.close();p.wait()
