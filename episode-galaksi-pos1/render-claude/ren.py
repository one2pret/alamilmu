import sys,json,ctypes,subprocess,os,numpy as np,cairocffi as C
from math import *
lib=ctypes.CDLL('./eng.so');pf=lambda a:a.ctypes.data_as(ctypes.c_void_p)
W,H,DUR=1080,1920,43.7
WD=json.load(open('words.json'))
PH=[[3,2,3,2,2],[3,3,3,2,2,2,2,2],[2,4,3,3,3,3,3],[3,3,3,2,3,2,3,2],[2,3,3,1,4,2,2],[3,2,3,1,3,3]]
phr=[];i=0
for s,p in enumerate(PH):
    n=sum(1 for w in WD if w[0]==s);assert sum(p)==n,(s,sum(p),n)
    for k in p: phr.append(WD[i:i+k]);i+=k
GOLD=(1,.75,.26);BLUE=(.50,.82,1);WHT=(.97,.97,.95);GRY=(.62,.68,.74);COR=(1,.52,.42)
_k=[0]+[ceil((p[0][2]-.08)*60)/60 for p in phr[1:]]
KF=[_k[0]]
for q in _k:
    if q-KF[-1]>1.6:KF.append(q)
def cl(x):return max(0,min(1,x))
def ease(a,b,t):
    x=cl((t-a)/(b-a));return x*x*x*(x*(6*x-15)+10)
def out(a,d,t):return 1-(1-cl((t-a)/d))**3
nz=lambda v:v/np.linalg.norm(v)
rd=radians
def mixk(K,t):
    for (a,b,u),(c,d,v) in zip(K,K[1:]):
        if t<d: return u if t<c else u+(v-u)*ease(c,d,t)
    return K[-1][2]
def proj(p,c):
    d,r,u,S,cx,cy=c;D=2600/S;q=D-p@d;k=D/max(q,D*.06);return cx+S*k*(p@r),cy-S*k*(p@u),q>D*.08
def txt(x,s,px,py,size,col,a=1,w=600,semi=False,al='l',track=0):
    if a<=.004:return 0
    x.select_font_face(f"barlow{'semicondensed' if semi else ''}{w}");x.set_font_size(size)
    ws=[x.text_extents(ch)[4] for ch in s];tw=sum(ws)+track*(len(s)-1) if track else x.text_extents(s)[4]
    px-=tw/2 if al=='c' else tw if al=='r' else 0
    def go(ox,oy):
        if track:
            q=px
            for ch,v in zip(s,ws):x.move_to(q+ox,py+oy);x.show_text(ch);q+=v+track
        else:x.move_to(px+ox,py+oy);x.show_text(s)
    x.set_source_rgba(0,0,0,.6*a);[go(*o) for o in((0,2),(-2,0),(2,0),(0,-2))];x.set_source_rgba(*col,a);go(0,0);return tw
def seg(x,p,q,col,a,w=2,dash=None):
    x.set_dash(dash or []);x.set_line_width(w);x.set_source_rgba(*col,a);x.new_path();x.move_to(p[0],p[1]);x.line_to(q[0],q[1]);x.stroke();x.set_dash([])
def mark(x,p,col,a,t,r=7,ring=30):
    X,Y,v=p
    if a<=0 or not v:return
    x.new_path();x.set_source_rgba(0,0,0,.6*a);x.arc(X,Y,r+3,0,7);x.fill();x.set_source_rgba(*col,a);x.arc(X,Y,r,0,7);x.fill()
    for k in(0,1):
        f=(t*.7+k*.5)%1;x.set_line_width(2);x.set_source_rgba(*col,a*(1-f)*.7);x.new_path();x.arc(X,Y,r+f*ring,0,7);x.stroke()
def label(x,p,end,small,big,col,t,t0,t1,size=46,al='l',tb=None,dot=True):
    a=out(t0,.35,t)*(1-ease(t1,t1+.35,t))
    if a<=0:return
    if dot:mark(x,p,col,a,t-t0)
    f=out(t0,.4,t);X,Y=p[:2];ex,ey=end;seg(x,p,(X+(ex-X)*f,Y+(ey-Y)*f),col,.85*a)
    s=1 if al=='l' else -1;g=out(t0+.2,.35,t)*a;seg(x,(ex,ey),(ex+s*150*g,ey),col,.85*a*g)
    txt(x,small,ex+s*4,ey-12,29,WHT,g,600,al=al,track=2)
    if big:txt(x,big,ex+s*4,ey+size*.92,size,col,g*(out(tb,.3,t) if tb else 1),700,al=al)
def subtitle(x,t):
    for i,p in enumerate(phr):
        t0=p[0][2]-.08 if i else -1;t1=min(phr[i+1][0][2]-.08,p[-1][3]+.45) if i+1<len(phr) else 99
        if not t0<=t<t1:continue
        x.select_font_face('barlow700');sz=64;x.set_font_size(sz);full=' '.join(w[1] for w in p);tw=x.text_extents(full)[4]
        if tw>900:sz*=900/tw;x.set_font_size(sz);tw=900
        X=540-tw/2;sp=x.text_extents('a b')[4]-x.text_extents('ab')[4];up=8*(1-out(t0,.18,t)) if i else 0
        nx=[q for q in p if q[2]-.04<=t]
        for w in p:
            act=bool(nx) and nx[-1] is w and t<w[3]+.15;col=GOLD if act else WHT if t>=w[2]-.04 else (.64,.68,.72)
            wd=x.text_extents(w[1])[4];x.set_source_rgba(0,0,0,.75)
            for o in((0,3),(-2,0),(2,0),(0,-2)):x.move_to(X+o[0],396+o[1]+up);x.show_text(w[1])
            x.set_source_rgba(*col,1);x.move_to(X,396+up);x.show_text(w[1]);X+=wd+sp
GRN=(.52,.93,.62)
F0=rd(-38);SO=11.9
def TT(t):
    # waktu galaksi (juta tahun, 0 = sekarang); laju pelan saat kamera dekat
    q=-230*ease(.45,2.85,t)+230*ease(4.75,7.6,t)+230*ease(37.75,39.75,t)
    d=.55*(cl((t-8.2)/7.4)*7.4)+.55*(cl((t-21.6)/7.4)*7.4)
    return q+d
def sun(t):
    a=F0-2*pi*TT(t)/230;return a,np.array([26*cos(a),26*sin(a),0.])
Z=[(0,0,0.),(6.9,9.4,1.),(15.3,17.2,0.),(20.7,22.6,1.),(29.1,30.8,0.),(34.2,35.9,1.3),(37.3,38.9,0.)]
def cam(t):
    z=mixk(Z,t);S=SO*exp(z*log(400/SO))*(1+.0016*t)
    el=rd(57+3*sin(t*.12)-14*min(z,1));az=rd(-90+5*sin(t*.09)+18*min(z,1))
    d=np.array([cos(el)*cos(az),cos(el)*sin(az),sin(el)]);r=nz(np.cross(-d,[0,0,1.]));u=np.cross(r,-d)
    zz=min(z,1);b=1-SO/S*(1-zz) if z>0 else 0
    return d,r,u,S,510-10*zz,738+42*zz,b*sun(t)[1],z
def pj(p,c):return proj(np.asarray(p,float)-c[6],c[:6])
def ringp(a,c,R=26.):return pj([R*cos(a),R*sin(a),0],c)
def arc(x,c,a0,a1,col,al,w,n=160,fade=False):
    if al<=0 or abs(a1-a0)<1e-7:return
    p=ringp(a0,c)
    for i in range(1,n+1):
        q=ringp(a0+(a1-a0)*i/n,c)
        if p[2] and q[2] and -300<q[0]<1400 and -300<q[1]<2300:seg(x,p,q,col,al*(i/n if fade else 1),w)
        p=q
def comet(x,c,a,span,col,al,w,r=8):
    arc(x,c,a+span,a,col,al,w,120,True);q=ringp(a,c);x.new_path();x.arc(q[0],q[1],r,0,7);x.set_source_rgba(*col,al);x.fill()
def big(x,small,bigt,col,a,ys=1086,yb=1152,sz=64,ssz=32):
    if small:txt(x,small,510,ys,ssz,WHT,a,600,al='c',track=4)
    txt(x,bigt,510,yb,sz,col,a,700,al='c',track=1)
def sunglow(x,q,R,a=1):
    for rr,al in((R*5,.10),(R*3,.18),(R*1.9,.32)):
        g=C.RadialGradient(q[0],q[1],0,q[0],q[1],rr);g.add_color_stop_rgba(0,1,.80,.36,al*a*2);g.add_color_stop_rgba(1,1,.72,.25,0);x.set_source(g);x.new_path();x.arc(q[0],q[1],rr,0,7);x.fill()
    x.new_path();x.arc(q[0],q[1],R,0,7);x.set_source_rgba(1,.95,.78,a);x.fill()
def arrow(x,p,dx,dy,L,col,a,w):
    ex,ey=p[0]+dx*L,p[1]+dy*L;seg(x,p,(ex,ey),col,a,w);h=w*3.2+4
    for s in(1,-1):
        th=atan2(dy,dx)+pi+s*.5;seg(x,(ex,ey),(ex+h*cos(th),ey+h*sin(th)),col,a,w)
_r=np.random.default_rng(12)
NB=[]
while len(NB)<13:
    v=_r.uniform([-1.05,-.95],[1.05,.95])
    if hypot(*v)>.42 and all(hypot(*(v-q[0]))>.42 for q in NB):NB.append((v,_r.uniform(-.10,.10),_r.uniform(.88,1.12),_r.uniform(3.5,6)))
def fmt(n):return f'{int(n):,}'.replace(',','.')
def overlay(x,t,c):
    a,sp3=sun(t);z=c[7];q=pj(sp3,c);S=c[3];T=TT(t);far=1-min(1,z)
    # cincin orbit
    if z<.75:arc(x,c,0,2*pi,(.72,.82,.95),.50*(1-z/.75)*(1-.45*ease(17,18,t)*(1-ease(29,30,t))),1.8,200)
    if z>.25:
        # garis jalur dengan tanda tetap di kerangka galaksi
        g=min(1,(z-.25)/.5);st=.012;m0=floor((a-.12)/st)
        for m in range(m0,m0+int(.24/st)+2):
            f=1-abs((m+.25)*st-a)/.12
            if f>0:seg(x,ringp(m*st,c),ringp((m+.5)*st,c),(.75,.85,.98),.55*g*min(1,f*1.6),3)
    # 1: mundur satu putaran
    if t<8.4:
        mv=ease(.45,.9,t)*(1-ease(2.6,3.1,t));arc(x,c,F0,a,GOLD,.9*(mv+.55*(1-mv)*(1 if .9<t<4.7 else 0))*(1-ease(4.3,4.8,t)),4)
        f2=ease(4.75,5.2,t)*(1-ease(7.3,8.0,t))
        if f2>0:arc(x,c,a+min(1.6,2*pi*(T+230)/230),a,GOLD,f2,5,100,True)
        g=1-ease(4.4,4.75,t);n=abs(round(T))
        if t<4.8:big(x,None if t<.4 else 'JUTA TAHUN LALU' ,'SEKARANG' if n==0 else f'±{n}' if n>=229 else str(n),GOLD,g,1150,1100,76,30) if n else big(x,None,'SEKARANG',GOLD,g,1150,1100,64)
        g=ease(4.8,5.1,t)*(1-ease(8.0,8.4,t))
        if g>0:big(x,'JUTA TAHUN LALU' if n else None,str(n) if n else 'SEKARANG',GOLD,g,1150,1100,76,30)
    # Matahari
    R=6.5+9*min(1,z)
    sunglow(x,q,R)
    g=(1-ease(.55,.95,t))
    if g>0:txt(x,'KAMU DI SINI',q[0]+6,q[1]+58,38,GOLD,g,700,al='c',track=1);mark(x,q,GOLD,g*.01,t)
    g=out(2.8,.3,t)*(1-ease(4.45,4.8,t))
    if g>0:mark(x,q,GRN,g,t-2.8,7,46);txt(x,'DINOSAURUS',min(q[0],770),q[1]+54,40,GRN,g,700,al='c',track=1);txt(x,'BARU MULAI MUNCUL',min(q[0],770),q[1]+88,27,WHT,g,600,al='c',track=1)
    # 2-3: dekat Matahari
    n0=ringp(a-.004,c);dx,dy=n0[0]-q[0],n0[1]-q[1];m=hypot(dx,dy)+1e-9;dx/=m;dy/=m
    g=out(9.0,.5,t)*(1-ease(15.2,15.7,t))
    if g>0:
        th=t*2.2;e=(q[0]+52*cos(th),q[1]+34*sin(th));x.save();x.translate(q[0],q[1]);x.scale(1,34/52);x.new_path();x.arc(0,0,52,0,7);x.restore();x.set_line_width(1.6);x.set_source_rgba(.6,.8,1,.6*g);x.stroke()
        x.new_path();x.arc(e[0],e[1],6,0,7);x.set_source_rgba(.42,.72,1,g);x.fill()
        txt(x,'MATAHARI',q[0],q[1]-62,26,WHT,g,600,al='c',track=2);txt(x,'BUMI, DAN KAMU',q[0],q[1]+76,26,(.62,.84,1),g,600,al='c',track=2)
        arrow(x,(q[0]+dx*74,q[1]+dy*74),dx,dy,190*out(9.3,.8,t),GOLD,g,6)
    g=out(9.85,.35,t)*(1-ease(12.4,12.8,t));k=828000*out(9.9,1.5,t)
    if g>0:big(x,'MENGELILINGI PUSAT GALAKSI','±'+fmt(round(k,-3))+' KM/JAM',GOLD,g,1082,1150,66,28)
    g=out(12.9,.35,t)*(1-ease(15.3,15.7,t))
    if g>0:big(x,'DALAM SEHARI',f'±{19.9*out(13.2,1.2,t):.1f} JUTA KM'.replace('.',','),GOLD,g)
    # 3: satu putaran
    g=out(17.0,.35,t)*(1-ease(20.5,20.95,t))
    if g>0:
        f=ease(17.2,20.1,t);arc(x,c,a,a-2*pi*f,GOLD,.95*g,5,220);w=ringp(a-2*pi*f,c);x.new_path();x.arc(w[0],w[1],9,0,7);x.set_source_rgba(1,.93,.7,g);x.fill()
        n=230*f;big(x,'SATU PUTARAN',('±230' if n>229.5 else str(int(n)))+' JUTA TAHUN',GOLD,g)
    # 4: jatuh bebas bersama
    g=out(22.6,.5,t)*(1-ease(28.9,29.4,t))
    if g>0:
        arrow(x,(q[0]+dx*30,q[1]+dy*30),dx,dy,120,GOLD,g,6);txt(x,'KITA',q[0]-30,q[1]-34,28,GOLD,g,700,al='c',track=2)
        rad=np.array([cos(a),sin(a),0]);tan_=np.array([sin(a),-cos(a),0])
        for i,(v,an,ln,sz) in enumerate(NB):
            h=out(24.75+.07*i,.35,t)*g
            if h<=0:continue
            w=pj(sp3+rad*v[0]+tan_*(v[1]+.012*(ln-1)*(t-25)*6),c)
            if not(60<w[0]<930 and 480<w[1]<1040):continue
            x.new_path();x.arc(w[0],w[1],sz,0,7);x.set_source_rgba(.85,.92,1,h);x.fill();ca,sa_=cos(an),sin(an);arrow(x,(w[0]+dx*14,w[1]+dy*14),dx*ca-dy*sa_,dx*sa_+dy*ca,78*ln*out(25.7,.7,t),(.72,.86,1),h*.9*out(25.7,.2,t),3.5)
        big(x,None,'JATUH BEBAS BERSAMA',GOLD,out(23.1,.35,t)*(1-ease(24.6,24.9,t)),sz=60)
        big(x,'BINTANG DI SEKITAR KITA','MELAJU HAMPIR SEARAH',(.72,.86,1),out(25.9,.35,t)*g,1090,1150,52,28)
    # 5: dua puluh putaran, era, manusia
    g=out(30.7,.3,t)*(1-ease(33.2,33.55,t))
    if g>0:
        f=ease(30.75,32.75,t);n=20*f;comet(x,c,a-2*pi*n,min(5.2,2*pi*n) if f<1 else 5.2*(1-cl((t-32.75)/.35)),GOLD,g,6,9)
        big(x,'SEJAK MATAHARI LAHIR',('±20' if f>=.995 else str(int(n)))+' PUTARAN',GOLD,g)
    g=out(33.4,.25,t)*(1-ease(37.2,37.6,t))
    if g>0:
        f=ease(33.4,34.25,t);b0=a+2*pi;b1=a+2*pi*66/230;arc(x,c,b0,b0+(b1-b0)*f,GRN,.85*g,6,160)
        h=g*out(33.75,.3,t)*max(0,1-z*2.2);w=ringp(a+2*pi*150/230,c);txt(x,'ERA DINOSAURUS',max(w[0],235),w[1]-26,30,GRN,h,700,al='c',track=1)
        hw=rd(300e3/230e6*360);h=g*out(35.0,.4,t);arc(x,c,a+hw,a,(1,.55,.42),h,9,20)
        if z>.8:
            e=ringp(a+hw,c);h*=ease(35.3,35.8,t);nx_,ny=-dy,dx
            for w in(e,q):seg(x,(w[0]-nx_*30,w[1]-ny*30),(w[0]+nx_*30,w[1]+ny*30),(1,.55,.42),h,3)
            mx,my=(e[0]+q[0])/2,(e[1]+q[1])/2;txt(x,'MANUSIA MUNCUL',e[0]-20,e[1]-52,28,WHT,h,600,al='c',track=1);txt(x,'SEKARANG',q[0]+44,q[1]+52,28,GOLD,h,600,track=1)
    g=out(35.4,.35,t)*(1-ease(37.2,37.6,t))
    if g>0:big(x,'SELURUH SEJARAH MANUSIA MODERN','±0,5° DARI 360°',(1,.62,.48),g,1084,1150,62,28)
    # 6: satu putaran lagi
    if t>37.7:
        T6=230*ease(37.75,39.75,t);g=out(37.9,.3,t);arc(x,c,a+min(2*pi*T6/230,2*pi),a,GOLD,.9*g,5,200)
        h=1-ease(41.2,41.6,t);n=round(T6);big(x,'JUTA TAHUN LAGI',f'±{n}' if n==230 else str(n),GOLD,g*h,1150,1100,76,30)
        h=out(41.0,.35,t);mark(x,q,(.55,.82,1),h,t-41,7,46);txt(x,'BUMI: ?',min(q[0],800),q[1]+62,46,(.62,.84,1),h,700,al='c',track=2)
        big(x,None,'TULIS JAWABANMU DI KOMENTAR',WHT,out(41.7,.35,t),sz=40)
    txt(x,'SELAMA VIDEO INI, KAMU MENEMPUH '+fmt(230*t)+' KM',510,452,25,GOLD,.95*out(12.9,.5,t),600,True,'c',1.5)
    txt(x,'SIMULASI  •  TIDAK BERSKALA  •  SUMBER: NASA, NHM',510,1212,23,GRY,.95,600,True,'c',1)
    subtitle(x,t)
buf=np.zeros((H,W,4),np.uint8)
def frame(t):
    c=cam(t);d,r,u,S,cx,cy,tg,z=c;zz=min(z,1)
    P=np.array([*d,*r,*u,*tg,S,cx,cy,TT(t),1-.45*zz,1.0,ease(.80,1.0,zz),sun(t)[0],t,F0-rd(27)],'f4')
    lib.render(pf(P),pf(buf))
    s=C.ImageSurface(C.FORMAT_RGB24,W,H,data=memoryview(buf.reshape(-1)),stride=W*4);x=C.Context(s);x.set_line_cap(C.LINE_CAP_ROUND)
    overlay(x,t,c);s.flush();return buf
if __name__=='__main__':
    if sys.argv[1]=='s':
        import cv2,time
        for v in sys.argv[2:]:
            q=time.time();cv2.imwrite(f's_{v}.jpg',frame(float(v))[:,:,:3],[1,90]);print(v,round(time.time()-q,3),end=' ')
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s','1080x1920','-r','60','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','veryfast','-threads','1','-b:v','8.5M','-maxrate','12M','-bufsize','16M','-g','600','-sc_threshold','0','-force_key_frames',','.join(f'{q-a/60:.4f}' for q in KF if q>=a/60),'-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o+'.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i/60).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename(o+'.tmp.mp4',o)
