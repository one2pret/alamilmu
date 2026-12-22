import sys,json,ctypes,subprocess,os,numpy as np,cairocffi as C
from math import *
lib=ctypes.CDLL('./eng.so');pf=lambda a:a.ctypes.data_as(ctypes.c_void_p);lib.hel_r.restype=ctypes.c_float;lib.hel_r.argtypes=[ctypes.c_float]*4
W,H,DUR=1080,1920,42.0
WD=json.load(open('words.json'))
PH=[[3,3,2,3,3,2],[3,3,2,3,2,3],[2,3,4,2,2,2],[4,3,2,2,3,2,2],[2,2,3,3,2,3,2],[1,2,2,3,2,3,3,2,2]]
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
V1=np.array([cos(rd(35)),0,sin(rd(35))]);V2=np.array([cos(rd(32))*cos(rd(34)),cos(rd(32))*sin(rd(34)),-sin(rd(32))])
def mixk(K,t):
    for (a,b,u),(c,d,v) in zip(K,K[1:]):
        if t<d: return u if t<c else u+(v-u)*ease(c,d,t)
    return K[-1][2]
# (mulai transisi, selesai, nilai)
KS=[(0,0,log(2.15)),(5.5,7.9,log(15.5)),(12.7,15.1,log(2.32)),(20.0,21.9,log(2.75)),(27.0,28.6,log(2.55)),(34.1,36.2,log(2.55))]
KA=[(0,0,-20.),(5.5,7.9,-50.),(12.7,15.1,-24.),(20.0,21.9,-34.),(27.0,28.6,-16.),(34.1,36.2,-14.)]
KX=[(0,0,515.),(5.5,7.9,500.),(12.7,15.1,515.),(27.0,28.6,510.),(34.1,36.2,600.)]
KY=[(0,0,860.),(5.5,7.9,790.),(12.7,15.1,860.),(20.0,21.9,850.),(27.0,28.6,960.),(34.1,36.2,1020.)]
def cam(t):
    S=exp(mixk(KS,t)+.004*t*(1 if t<34 else -1.6)+(.0 if t<34 else .22));a=rd(mixk(KA,t)-t*.3);x=.04
    d=nz(np.array([x,-cos(a),sin(a)]));up=np.array([1.,0,0]);r=nz(np.cross(-d,up));u=np.cross(r,-d)
    return d,r,u,S,mixk(KX,t),mixk(KY,t)
def proj(p,c):
    d,r,u,S,cx,cy=c;D=2600/S;q=D-p@d;k=D/max(q,D*.06);return cx+S*k*(p@r),cy-S*k*(p@u),q>D*.08
def yr(t):
    if t<28.0:return 1977.7
    if t<30.75:return 1977.7+(2012.65-1977.7)*cl((t-28.0)/2.75)
    if t<31.65:return 2012.65+.35*(t-30.75)/.9
    if t<33.75:return 2013.0+(2018.85-2013.0)*(t-31.65)/2.1
    if t<34.3:return 2018.85
    return 2018.85+(2026.97-2018.85)*ease(34.3,36.2,t)
def vpos(y):return V1*(y-1977.7)*3.49,V2*max(0,(y-1977.7)*3.02)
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
def craft(x,X,Y,s,a,rot):
    x.save();x.translate(X,Y);x.rotate(rot);x.scale(s,s);x.set_line_cap(C.LINE_CAP_ROUND)
    x.set_source_rgba(.75,.78,.82,a);x.set_line_width(.07);x.new_path();x.move_to(0,.1);x.line_to(1.9,.55);x.stroke();x.move_to(0,.1);x.line_to(-1.15,.7);x.stroke()
    x.set_source_rgba(.95,.78,.38,a);x.rectangle(-.36,-.02,.72,.3);x.fill()
    x.set_source_rgba(.55,.58,.64,a);x.rectangle(-1.35,.6,.42,.2);x.fill()
    x.save();x.translate(0,-.3);x.scale(.85,.33);x.new_path();x.arc(0,0,1,0,2*pi);x.restore();x.set_source_rgba(.93,.94,.95,a);x.fill_preserve();x.set_source_rgba(.45,.5,.56,a);x.set_line_width(.05);x.stroke()
    x.set_source_rgba(.4,.45,.5,a);x.move_to(0,-.3);x.line_to(0,-.85);x.stroke();x.new_path();x.arc(0,-.85,.09,0,7);x.fill();x.restore()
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
PL=[('BUMI',1,2.2,(.45,.75,1),5,1.),('JUPITER',5.2,.2,(.93,.78,.6),7,.18),('SATURNUS',9.55,3.6,(.95,.86,.62),6.5,.1),('URANUS',19.2,5.3,(.6,.9,.93),6,.05),('NEPTUNUS',30.07,.95,(.42,.56,1),6.5,.035)]
def overlay(x,t,c):
    S=c[3];z=cl((S-4)/8)
    oa=(.30+.25*z)*(1-.4*ease(20,21,t)*(1-ease(27,28,t)))
    for n,r,ph,col,sz,om in PL:
        if r*S<14:continue
        x.new_path()
        for k in range(97):
            q=proj(np.array([r*cos(k*pi/48),r*sin(k*pi/48),0]),c);(x.line_to if k else x.move_to)(q[0],q[1])
        hl=n=='NEPTUNUS';bo=ease(15.6,16.4,t)*(1-ease(19.8,20.3,t)) if hl else 0
        x.set_line_width(1.5+1.5*bo);x.set_source_rgba(*(col if bo>0 else (.7,.8,.95)),oa+.5*bo);x.stroke()
    sp=proj(np.zeros(3),c);rs=3.2+S*.42
    x.new_path();x.arc(sp[0],sp[1],rs,0,7);x.set_source_rgba(1,.95,.8,1);x.fill()
    for n,r,ph,col,sz,om in PL:
        if r*S<14:continue
        q=proj(np.array([r*cos(ph+om*t*.6),r*sin(ph+om*t*.6),0]),c);R=sz*(.55+.75*z)
        x.new_path();x.arc(q[0],q[1],R,0,7);x.set_source_rgba(*col,1);x.fill()
        a=ease(7.2,8.2,t)*(1-ease(12.6,13.2,t))
        if n!='URANUS' or 1: txt(x,n,q[0]+R+7,q[1]+8,22,WHT,a*.95,600,True,track=1)
    # 1: dua wahana, kamu di sini
    a=1-ease(5.3,5.9,t)
    if a>0:
        p1,p2=vpos(2026.97)
        for p,n,t0,al in((p1,'VOYAGER 1',.25,'r'),(p2,'VOYAGER 2',.55,'l')):
            q=proj(p,c);g=a*out(t0,.35,t);mark(x,q,WHT,g,t-t0,7,44)
            txt(x,n,q[0]+(18 if al=='l' else -18),q[1]-14,28,WHT,g,600,al=al,track=2)
        label(x,sp,(590,1000),'','KAMU DI SINI',GOLD,t,4.15,5.4,dot=False)
    # 2: angin surya
    g=out(8.7,.4,t)*(1-ease(12.5,12.9,t))
    n=int(round(400*out(8.8,1.0,t)));txt(x,f'±{n} KM/DETIK',510,1150,64,GOLD,g,700,al='c',track=1)
    txt(x,'ANGIN SURYA',510,1086,32,WHT,out(11.75,.35,t)*(1-ease(12.5,12.9,t)),600,al='c',track=4)
    # 3: penggaris jarak
    g=out(15.0,.35,t)*(1-ease(19.9,20.3,t))
    if g>0:
        L=122*ease(15.0,16.5,t);e=proj(V1*L,c);seg(x,sp,e,GOLD,.95*g,3)
        dx,dy=e[0]-sp[0],e[1]-sp[1];m=hypot(dx,dy)+1e-6;nx_,ny=-dy/m,dx/m
        for k in range(1,5):
            if L>=30.07*k-1.5:
                q=proj(V1*30.07*k,c);s=11;seg(x,(q[0]-nx_*s,q[1]-ny*s),(q[0]+nx_*s,q[1]+ny*s),GOLD,g,3)
                txt(x,f'{k}×',q[0]-nx_*30,q[1]-ny*30+8,30 if k<4 else 40,GOLD if k==4 else WHT,g*out(15.0+.36*k,.25,t),700,al='c')
        txt(x,'1× = JARAK NEPTUNUS',600,1000,26,(.62,.74,1),g*out(16.3,.35,t),600,True,track=1)
        q=out(18.9,.4,t)*g;txt(x,'HELIOSFER',510,1100,84,BLUE,q,700,al='c',track=6)
        txt(x,'TEPI ±4× JARAK NEPTUNUS',510,1150,34,WHT,q*out(19.2,.3,t),600,al='c',track=1)
    # 4: sinar kosmik
    g=out(22.7,.35,t)*(1-ease(27.0,27.4,t));txt(x,'SINAR KOSMIK',510,1078,34,WHT,g,600,al='c',track=4)
    txt(x,'SEBAGIAN BESAR TERTAHAN',510,1144,60,COR,g*out(24.35,.35,t),700,al='c',track=1)
    g=out(20.5,.3,t)*(1-ease(22.0,22.4,t));txt(x,'BUKAN DINDING PADAT',510,1130,44,BLUE,g,700,al='c',track=2)
    # 5-6: lintasan voyager
    if t>27.3:
        y=yr(t);p1,p2=vpos(y);a=ease(27.4,28.0,t);f6=ease(34.2,35.4,t)
        for p,yc,rc,col,V in((p1,2012.65,122,GOLD,V1),(p2,2018.85,124,BLUE,V2)):
            q=proj(p,c);seg(x,sp,q,col,a*(.9 if V is V1 else .9*(1-f6)),3)
            if y>=yc-.01:
                R=float(lib.hel_r(*V,t));w=proj(V*R,c);tc=30.75 if V is V1 else 33.75;f=cl((t-tc)/1.1)
                for k in(0,.25):
                    h=cl(f-k)
                    if 0<h<.75:x.set_line_width(3);x.set_source_rgba(*col,(1-h/.75));x.new_path();x.arc(w[0],w[1],8+h*110,0,7);x.stroke()
                x.new_path();x.arc(w[0],w[1],6,0,7);x.set_source_rgba(*col,a*(1 if V is V1 else 1-f6));x.fill()
        q1,q2=proj(p1,c),proj(p2,c)
        z6=ease(34.2,36.0,t);craft(x,q1[0],q1[1],17+27*z6,a,-.35+.05*sin(t*.5));craft(x,q2[0],q2[1],17,a*(1-z6),.35)
        h=1-ease(34.0,34.4,t)
        txt(x,'VOYAGER 1',q1[0]-40,q1[1]-26,28,WHT,a*h*out(27.5,.3,t),600,al='r',track=2)
        txt(x,'2012',q1[0]-40,q1[1]+22,50,GOLD,h*out(30.7,.3,t),700,al='r')
        txt(x,'VOYAGER 2',q2[0]+34,q2[1]-26,28,WHT,h*out(31.7,.3,t),600,track=2)
        txt(x,'2018',q2[0]+34,q2[1]+22,50,BLUE,h*out(33.7,.3,t),700)
        g=a*(1-ease(33.95,34.3,t));txt(x,'TAHUN',510,1080,28,GRY,g,600,al='c',track=4);txt(x,str(int(y+.0001)),510,1150,76,WHT,g,700,al='c',track=2)
    if t>35.8:
        q=proj(vpos(yr(t))[0],c);g=out(35.95,.4,t)
        txt(x,'VOYAGER 1: LEBIH DARI',478,512,32,WHT,g,600,track=1);txt(x,'1 HARI CAHAYA',478,576,66,GOLD,g,700,track=1)
        txt(x,'1 HARI CAHAYA = ±25,9 MILIAR KM',478,614,27,WHT,g*out(36.5,.4,t),600,True,track=1)
        g=out(37.0,.3,t);txt(x,'BUMI',sp[0]+22,sp[1]+10,28,WHT,g,600,track=2)
        for k in range(3):   # pesan melaju dari Bumi ke Voyager
            f=(t-38.4-k*.9)/1.7
            if 0<f<1:
                for m in range(14):
                    h=f-m*.012
                    if h>0:x.new_path();x.arc(sp[0]+(q[0]-sp[0])*h,sp[1]+(q[1]-sp[1])*h,7*(1-m/16),0,7);x.set_source_rgba(1,.95,.8,(1-m/14)*.8);x.fill()
        txt(x,'TULIS PESANMU DI KOMENTAR',510,1156,34,WHT,out(40.2,.4,t),600,al='c',track=2)
    txt(x,'SIMULASI  •  TIDAK BERSKALA  •  SUMBER: NASA, NOAA',510,1206,23,GRY,.95,600,True,'c',1)
    txt(x,'BENTUK: ILUSTRASI, MASIH DITELITI',510,1236,23,GRY,.95,600,True,'c',1)
    subtitle(x,t)
buf=np.zeros((H,W,4),np.uint8)
def frame(t):
    c=cam(t);d,r,u,S,cx,cy=c
    zin=ease(5.6,7.4,t)*(1-ease(12.9,14.6,t))
    shell=(1.0-.75*zin)*(1+.35*ease(17.6,18.8,t)*(1-ease(20,21.5,t)))
    P=np.array([*d,*r,*u,0,0,0,S,cx,cy,shell,.55+.75*zin,.9-.6*zin,1-.8*zin,ease(21.6,22.9,t)*(1-ease(27.0,27.8,t)),t,.55+.45*out(0,1.2,t) if t<2 else 1],'f4')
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
