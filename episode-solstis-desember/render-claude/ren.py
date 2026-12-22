import sys,json,ctypes,subprocess,os,numpy as np,cairocffi as C
from math import *
Z=np.load('pts.npz');la=np.radians(Z['la']).astype('f4');lo=np.radians(Z['lo']).astype('f4');kd=Z['kind'];rg=Z['reg']
lib=ctypes.CDLL('./eng.so');pf=lambda a:a.ctypes.data_as(ctypes.c_void_p)
W,H,FPS,DUR=1080,1920,60,32.0
WD=json.load(open('words.json'))
PH=[[4,3,2,4,3],[2,3,5,2,3,4],[1,3,4,2,3],[3,4,2,1,1,0],[3,2,2,2,3]]
PH=[[4,3,2,4,3],[2,3,5,2,2,3,2],[1,3,4,2,1],[3,3,2,1,2],[3,2,2,2,3]]
PH[2]=[1,3,3,3,3];PH[3]=[3,2,3,1,2]
phr=[];i=0
for s,p in enumerate(PH):
    assert sum(p)==sum(1 for w in WD if w[0]==s),(s,sum(p))
    for n in p: phr.append(WD[i:i+n]);i+=n
GOLD=(1,.75,.26);BLUE=(.47,.80,1);WHT=(.97,.97,.95);GRY=(.60,.66,.72)
E=radians(23.44);sE,cE=sin(E),cos(E)
def cl(x):return max(0,min(1,x))
def ease(a,b,t):
    x=cl((t-a)/(b-a));return x*x*x*(x*(6*x-15)+10)
def out(a,d,t):return 1-(1-cl((t-a)/d))**3
def lon0(t):return 166-28*t/32
def pos(lat,lon,t):
    a,h=radians(lat),radians(lon-lon0(t));u=cos(a)*cos(h)
    return np.array([-sE*sin(a)+cE*u,cos(a)*sin(h),cE*sin(a)+sE*u])
def nz(v):return v/np.linalg.norm(v)
KEYS=[0,13.1,15.0,19.5,21.0,25.4,27.0]
def cam(t):
    close=nz(pos(-1.6,117.6,t));side=np.array([sin(radians(3)),-cos(radians(3)),0.]);az=radians(-42-4*ease(21,25,t));sol=nz(np.array([cos(az),sin(az),-.10]))
    a=ease(13.1,15.1,t);b=ease(19.5,21.1,t);c=ease(25.3,27.0,t)
    d=nz(close*(1-a)+side*a) if t<15.1 else nz(side*(1-b)+sol*b) if t<21.1 else nz(sol*(1-c)+close*c)
    mix=lambda k,s,o,k2:(k*(1-a)+s*a) if t<15.1 else (s*(1-b)+o*b) if t<21.1 else (o*(1-c)+k2*c)
    q=ease(6.0,7.4,t)
    R=exp(mix(log((870+7*t)*(1-q)+870*q+3*q*(t-6)),log(312+2*(t-15)),log(284+1.5*(t-21)),log(870+6*(t-27))))
    cx=mix(520,480,490,525);cy=mix(800*(1-q)+715*q,812,738,785)
    D=mix(5,9,9,5)
    r=nz(np.cross(-d,[0,0,1]));u=np.cross(r,-d)
    return d,r,u,R,cx,cy,D
def proj(p,c):
    d,r,u,R,cx,cy,D=c;q=p@d;k=R*sqrt(D*D-1)/(D-q);return cx+k*(p@r),cy-k*(p@u),q>1/D+.01
def txt(x,s,px,py,size,col,a=1,w=600,semi=False,al='l',track=0):
    if a<=0:return 0
    x.select_font_face(f"barlow{'semicondensed' if semi else ''}{w}");x.set_font_size(size)
    ws=[x.text_extents(ch)[4] for ch in s] if track else None
    tw=sum(ws)+track*(len(s)-1) if track else x.text_extents(s)[4]
    px-= tw/2 if al=='c' else tw if al=='r' else 0
    def go(ox,oy):
        if track:
            q=px
            for ch,v in zip(s,ws): x.move_to(q+ox,py+oy);x.show_text(ch);q+=v+track
        else: x.move_to(px+ox,py+oy);x.show_text(s)
    x.set_source_rgba(0,0,0,.6*a);[go(*o) for o in((0,2),(-2,0),(2,0),(0,-2))];x.set_source_rgba(*col,a);go(0,0);return tw
def seg(x,p,q,col,a,w=2,dash=None):
    x.set_dash(dash or []);x.set_line_width(w);x.set_source_rgba(*col,a);x.new_path();x.move_to(*p);x.line_to(*q);x.stroke();x.set_dash([])
def mark(x,p,col,a,t,t0,r=7):
    X,Y,v=p
    if a<=0 or not v:return
    x.set_source_rgba(0,0,0,.6*a);x.new_path();x.arc(X,Y,r+3,0,7);x.fill();x.set_source_rgba(*col,a);x.new_path();x.arc(X,Y,r,0,7);x.fill()
    for k in(0,1):
        f=((t-t0)*.7+k*.5)%1;x.set_line_width(2);x.set_source_rgba(*col,a*(1-f)*.7);x.new_path();x.arc(X,Y,r+f*30,0,7);x.stroke()
def callout(x,p,end,big,small,col,t,t0,t1,size=46,al='l',ts=None):
    a=out(t0,.35,t)*(1-ease(t1,t1+.35,t))
    if a<=0:return
    mark(x,p,col,a,t,t0);f=out(t0,.4,t);X,Y,_=p;ex,ey=end
    seg(x,(X,Y),(X+(ex-X)*f,Y+(ey-Y)*f),col,.85*a,2)
    s=1 if al=='l' else -1;g=out(t0+.2,.35,t)*a
    L=150*g;seg(x,(ex,ey),(ex+s*L,ey),col,.85*a*g,2)
    txt(x,small,ex+s*4,ey-12,30,WHT,g,600,al=al,track=2)
    if big:txt(x,big,ex+s*4,ey+size*.9,size,col,g*(out(ts,.3,t) if ts else 1),700,al=al)
def parallel(x,lat,c,t,col,a,w=2.5,night=.22):
    P=[(pos(lat,l,t)) for l in range(-180,181,3)];Q=[proj(p,c) for p in P]
    for i in range(len(P)-1):
        if Q[i][2] and Q[i+1][2]:
            d=cl((P[i][0]+.05)/.1);seg(x,Q[i][:2],Q[i+1][:2],col,a*(night+(1-night)*d),w)
SC=[(0,6.12),(6.42,13.22),(13.52,19.48),(19.78,25.46),(25.76,31.28)]
def subtitle(x,t):
    for i,p in enumerate(phr):
        t0=p[0][2]-.08;t1=min(phr[i+1][0][2]-.08,p[-1][3]+.45) if i+1<len(phr) else 32
        if i==0:t0=-1
        if not t0<=t<t1:continue
        x.select_font_face('barlow700');sz=64;x.set_font_size(sz)
        full=' '.join(w[1] for w in p);tw=x.text_extents(full)[4]
        if tw>900: sz=64*900/tw;x.set_font_size(sz);tw=900
        X=540-tw/2;sp=x.text_extents('a b')[4]-x.text_extents('ab')[4];up=8*(1-out(t0,.18,t)) if i else 0
        for w in p:
            nx=[q for q in p if q[2]-.04<=t];act=bool(nx) and nx[-1] is w and t<w[3]+.15
            col=GOLD if act else WHT if t>=w[2]-.04 else (.62,.66,.70)
            x.set_font_size(sz);wd=x.text_extents(w[1])[4]
            x.set_source_rgba(0,0,0,.75)
            for ox,oy in((0,3),(-2,0),(2,0),(0,-2)): x.move_to(X+ox,396+oy+up);x.show_text(w[1])
            x.set_source_rgba(*col,1);x.move_to(X,396+up);x.show_text(w[1]);X+=wd+sp
def pv(p):return p
def overlay(x,t,c):
    P=lambda la_,lo_:proj(pos(la_,lo_,t),c)
    # source label
    txt(x,'SIMULASI TIDAK BERSKALA  •  WAKTU SOLSTIS: BMKG',510,1206,23,GRY,.95,600,True,'c',1)
    txt(x,'LAMA SIANG: HITUNGAN ASTRONOMIS',510,1236,23,GRY,.95,600,True,'c',1)
    # equator
    ea=max(.38*(1-ease(5.9,6.5,t)),out(25.9,.6,t)*.9)
    if ea>0 and(t<6.6 or t>25.8):
        L=[proj(pos(0,l,t),c) for l in np.arange(80,156,1.)]
        for a,b in zip(L,L[1:]):
            if a[2] and b[2]:seg(x,a[:2],b[:2],WHT,ea,2.2,[9,7] if 0 else None)
        q=P(0,141.5) 
        txt(x,'KHATULISTIWA',min(q[0],930),q[1]-14,24,WHT,ea*1.0 if t>10 else .8*out(.3,.4,t)*(1-ease(5.9,6.4,t)),600,True,'r',2)
    # scene 1
    callout(x,P(-6.2,106.82),(420,1010),'SIANG TERPANJANG','JAKARTA',GOLD,t,.5,5.95,54,ts=1.75)
    callout(x,P(3.59,98.67),(300,560),'SIANG TERPENDEK','MEDAN',BLUE,t,4.05,5.95,54,ts=5.2)
    # scene 2
    callout(x,P(5.89,95.32),(265,500),None,'SABANG',BLUE,t,6.5,12.95)
    callout(x,P(-10.73,123.05),(690,895),None,'ROTE',GOLD,t,10.55,12.95)
    a2=out(6.7,.4,t)*(1-ease(12.95,13.35,t))
    if a2>0:
        x0,sc=130,560/12.75
        rows=[(985,'SABANG',11+47/60,'±11 J 47 M',BLUE,7.7,10.0,6.6),(1075,'ROTE',12.75,'±12 J 45 M',GOLD,11.2,12.7,10.6)]
        x.set_source_rgba(.01,.02,.04,.72*a2);x.rectangle(100,938,860,226);x.fill()
        for y,n,h,v,col,s,e,ap in rows:
            g=a2*out(ap,.35,t)
            if g<=0:continue
            x.set_source_rgba(1,1,1,.10*g);x.rectangle(x0,y,560,30);x.fill()
            f=ease(s-.2,e-.5,t);x.set_source_rgba(*col,g);x.rectangle(x0,y,h*sc*f,30);x.fill()
            txt(x,n,x0,y-9,26,WHT,g,600,track=2)
            txt(x,v,710,y+29,46,col,g*out(s+.3,.4,t),700)
        seg(x,(x0,975),(x0,1112),GRY,.7*a2,2);txt(x,'0 JAM',x0,1138,22,GRY,a2,600,True)
        g=a2*out(12.2,.35,t)
        if g>0:
            xa,xb=x0+(11+47/60)*sc,x0+560
            for X in(xa,xb):seg(x,(X,985),(X,1118),WHT,.8*g,2,[5,5])
            seg(x,(xa,1118),(xb,1118),WHT,g,2.5);txt(x,'SELISIH ±58 MENIT',xb,1150,28,WHT,g,700,al='r',track=1)
    # scene 3
    a3=out(14.6,.5,t)*(1-ease(19.35,19.8,t))
    if a3>0:
        for l,col in((5.89,BLUE),(-10.73,GOLD)):parallel(x,l,c,t,col,.95*a3*out(15.6,.6,t),3)
        N=np.array([-sE,0,cE]);n1,s1=proj(N,c),proj(-N,c);cx,cy=c[4],c[5]
        for p in(n1,s1):
            q=(cx+(p[0]-cx)*1.26,cy+(p[1]-cy)*1.26);seg(x,p[:2],q,WHT,a3,4)
        seg(x,n1[:2],s1[:2],WHT,.28*a3,2,[6,8])
        g=a3*out(14.95,.45,t);R=c[3]
        seg(x,(cx,cy-R*.2),(cx,cy-R*1.2),GRY,.9*g,2,[7,7])
        x.set_line_width(3);x.set_source_rgba(*GOLD,g);x.new_path();x.arc_negative(cx,cy,R*1.12,-pi/2,-pi/2-E*g if g>0 else -pi/2);x.stroke()
        txt(x,'SUMBU MIRING',cx+22,cy-R*1.2+14,28,WHT,g,600,track=1);txt(x,'±23,5°',cx+22,cy-R*1.2+64,50,GOLD,g,700)
        g=a3*out(16.9,.4,t);X,Y=s1[0],s1[1]
        txt(x,'KUTUB SELATAN',690,1106,26,WHT,g,600,track=1);txt(x,'TERANG 24 JAM',690,1142,28,GOLD,g,700,True)
        seg(x,(X+8,Y),(682,1098),GOLD,.8*g,2)
        g=a3*out(18.7,.4,t)
        txt(x,'KUTUB UTARA',70,520,26,WHT,g,600,track=1);txt(x,'GELAP 24 JAM',70,556,28,BLUE,g,700,True)
        seg(x,(n1[0]-6,n1[1]+2),(264,522),BLUE,.8*g,2)
        g=a3*out(17.25,.4,t);txt(x,'ARAH',935,600,24,GRY,g,600,al='r',track=2);txt(x,'MATAHARI',935,634,32,GOLD,g,700,al='r')
        seg(x,(815,655),(931,655),GOLD,g,3);seg(x,(918,645),(931,655),GOLD,g,3);seg(x,(918,665),(931,655),GOLD,g,3)
    # scene 4
    a4=out(20.6,.4,t)*(1-ease(25.2,25.6,t))
    if a4>0:
        l0=lon0(t);parallel(x,-23.44,c,t,GOLD,.75*a4,2.5,.15);parallel(x,0,c,t,WHT,.35*a4,1.8,.2)
        f=ease(20.8,22.75,t);L=[P(-23.44*k/40*f,l0) for k in range(41)]
        for a,b in zip(L,L[1:]):seg(x,a[:2],b[:2],GOLD,a4,5)
        p0,p1=L[0],L[-1];mark(x,p1,GOLD,a4,t,20.6,10)
        seg(x,p0[:2],(690,560),WHT,.6*a4,2);txt(x,'KHATULISTIWA',696,528,24,WHT,a4,600,True,track=1);txt(x,'23 SEP',696,562,30,WHT,a4,700)
        g=a4*out(22.45,.4,t);e=(690,925);seg(x,p1[:2],e,GOLD,.85*g,2);txt(x,'MATAHARI TEGAK LURUS',e[0]+6,e[1]+4,26,WHT,g,600,True,track=1);txt(x,'23,4° LS',e[0]+6,e[1]+46,42,GOLD,g,700)
        g=a4*out(24.1,.35,t)
        if g>0:
            tw=8*(1-g);txt(x,'SOLSTIS DESEMBER',510,1092+tw,80,GOLD,g,700,al='c',track=2)
            txt(x,'22 DES 2026  ·  03.49 WIB',510,1146+tw,40,WHT,g*out(24.75,.35,t),600,al='c',track=1)
    # scene 5
    if t>25.8:
        cs=[('MEDAN',3.59,98.67,0,28.35,'r'),('MANADO',1.47,124.84,0,28.5,'l'),('TARAKAN',3.3,117.63,0,28.65,'l'),
            ('JAKARTA',-6.2,106.82,1,26.7,'r'),('MAKASSAR',-5.14,119.43,1,27.0,'l'),('KUPANG',-10.18,123.6,1,27.15,'l'),('DENPASAR',-8.65,115.22,1,26.85,'b'),('JAYAPURA',-2.53,140.72,1,27.3,'rb')]
        for n,a_,b_,s,ap,al in cs:
            g=out(ap,.3,t);p=P(a_,b_);col=GOLD if s else BLUE
            if g<=0:continue
            mark(x,p,col,g,t,ap+a_*.1,6)
            if al=='l':txt(x,n,p[0]+16,p[1]-8,23,WHT,g,600,True,track=1)
            elif al=='r':txt(x,n,p[0]-14,p[1]+26,23,WHT,g,600,True,'r',1)
            else:txt(x,n,p[0]+(0 if al=='b' else 8),p[1]+36,23,WHT,g,600,True,'c' if al=='b' else 'r',1)
        g=out(27.3,.4,t);txt(x,'SELATAN',510,1040,30,WHT,g,600,al='c',track=4);txt(x,'TIM PANJANG',510,1104,68,GOLD,g,700,al='c',track=2)
        g=out(29.0,.4,t);txt(x,'UTARA',510,490,30,WHT,g,600,al='c',track=4);txt(x,'TIM PENDEK',510,554,68,BLUE,g,700,al='c',track=2)
        txt(x,'TULIS KOTAMU DI KOMENTAR',510,1156,30,WHT,out(30.2,.4,t),600,al='c',track=2)
    subtitle(x,t)
buf=np.zeros((H,W,4),np.uint8)
def frame(t):
    c=cam(t);d,r,u,R,cx,cy,D=c
    rays=ease(13.8,15.2,t)*(1-ease(25.3,26.3,t))+.0
    sc=.16*(1-out(0,1.1,t))
    tint=ease(26.2,27.4,t)
    P=np.array([*d,*r,*u,R,cx,cy,D,radians(lon0(t)),ease(420,760,R),tint,sc,rays,t,ease(420,800,R)*.8],'f4')
    lib.render(len(la),pf(la),pf(lo),pf(kd),pf(rg),pf(P),pf(buf))
    s=C.ImageSurface(C.FORMAT_RGB24,W,H,data=memoryview(buf.reshape(-1)),stride=W*4);x=C.Context(s);x.set_line_cap(C.LINE_CAP_ROUND)
    overlay(x,t,c);s.flush();return buf
if __name__=='__main__':
    if sys.argv[1]=='s':
        import cv2,time
        for v in sys.argv[2:]:
            q=time.time();cv2.imwrite(f's_{float(v):05.2f}.jpg',frame(float(v))[:,:,:3],[1,90]);print(v,round(time.time()-q,3))
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);o=sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s','1080x1920','-r','60','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','veryfast','-threads','1','-b:v','8.5M','-maxrate','12M','-bufsize','16M','-g','120','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i/60).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename(o+'.tmp.mp4',o)
