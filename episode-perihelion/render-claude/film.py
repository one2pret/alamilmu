"""Perihelion: gambar tiap adegan. u = detik sejak adegan mulai (waktu kata disetel sesudah narasi masuk)."""
import sys,os
D_=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.chdir(D_);import importlib.util as iu
q=iu.spec_from_file_location('bmf','bm/film.py');g=iu.module_from_spec(q);q.loader.exec_module(g)
G=g.G;np,cv2,math,W,H,GOLD,WHITE,C=g.np,g.cv2,g.math,g.W,g.H,g.GOLD,g.WHITE,g.C
from functools import lru_cache
e=g.e;MR=(255,120,96);BI=(150,200,255);HJ=(150,235,170)
def lukis(fr,f):
    s=C.ImageSurface(C.FORMAT_ARGB32,W,1400);x=C.Context(s);x.set_line_cap(C.LINE_CAP_ROUND);x.set_line_join(C.LINE_JOIN_ROUND);f(x)
    b=np.frombuffer(s.get_data(),np.uint8).reshape(1400,W,4);a=b[...,3:];o=fr[:1400].astype(np.uint16);fr[:1400]=(o*(255-a)//255+b[...,[2,1,0]]).clip(0,255).astype(np.uint8);return fr
def rona(x,c,a=1):x.set_source_rgba(c[0]/255,c[1]/255,c[2]/255,a)
def garis(x,P,w,c):
    rona(x,c);x.set_line_width(w);x.move_to(*P[0])
    if len(P)==3:       # siku/lutut melengkung halus
        a,b,d=P;x.curve_to(a[0]+(b[0]-a[0])*.75,a[1]+(b[1]-a[1])*.75,d[0]+(b[0]-d[0])*.75,d[1]+(b[1]-d[1])*.75,*d)
    else:[x.line_to(*p) for p in P[1:]]
    x.stroke()
def kaus(x,px,py,rot,s,t,c=(26,158,184)):
    k=12*math.sin(t*6);x.save();x.translate(px,py);x.rotate(rot);x.scale(s,s);x.move_to(-8,-10);x.curve_to(22,16,58,14,86,-12);x.line_to(160,-34);x.line_to(180,28);x.line_to(132,48)
    x.curve_to(146+k*.4,106,126+k,146,150+k*1.6,200);x.curve_to(98+k,226,48+k,186,-8+k*1.6,212);x.curve_to(8+k,146,-12+k*.4,106,0,56);x.line_to(-46,50);x.line_to(-42,-8);x.close_path();rona(x,c);x.fill_preserve();rona(x,(8,14,24));x.set_line_width(8);x.stroke()
    rona(x,(10,70,90),.7);x.set_line_width(6)
    for a in(44,92):x.move_to(a,60);x.curve_to(a+10+k*.5,110,a-10+k,146,a+4+k*1.4,186);x.stroke()
    x.restore()
def orang(x,px,py,s,ki,ka,kulit=(9,5,8),celana=None,jaket=None,syal=None,muka=0,topi=None,leb=1,lompat=0):
    """kaki di (px,py); ki/ka = titik siku dan tangan relatif bahu, sudah berskala orang"""
    x.save();x.translate(px,py-lompat);x.scale(s,s);cl=celana or kulit;bd=jaket or kulit;w=1.0
    for d in(-1,1):garis(x,[(d*22,-178),(d*44,-92),(d*52,-10)],44,cl if jaket else kulit)
    for d in(-1,1):garis(x,[(d*52,-4),(d*76,-2)],26,(20,22,34) if jaket else kulit)
    if celana and not jaket:
        for d in(-1,1):garis(x,[(d*22,-180),(d*38,-112)],58,celana)
    for (a,b),d in((ki,-1),(ka,1)):garis(x,[(d*42*leb,-368),a,b],46 if jaket else 32,bd);jaket and (rona(x,syal or kulit),x.arc(*b,21,0,7),x.fill())
    x.move_to(-58*leb,-384);x.curve_to(-26,-404,26,-404,58*leb,-384);x.curve_to(56*leb,-300,40*leb,-250,46*leb,-166);x.line_to(-46*leb,-166);x.curve_to(-40*leb,-250,-56*leb,-300,-58*leb,-384);rona(x,bd);x.fill()
    if celana and not jaket:x.rectangle(-47,-196,94,40);rona(x,celana);x.fill()
    garis(x,[(0,-390),(0,-425)],34,kulit);x.arc(0,-470,47,0,7);rona(x,kulit);x.fill()
    if syal:
        garis(x,[(-34,-404),(0,-392),(34,-404)],32,syal);garis(x,[(20,-392),(30,-345),(26,-300)],26,syal)
    if topi:x.arc(0,-478,50,math.pi,0);rona(x,topi);x.fill();garis(x,[(-48,-478),(48,-478)],18,tuple(min(255,v+40) for v in topi));x.arc(0,-534,15,0,7);x.fill()
    if muka:
        rona(x,(40,24,20))
        for d in(-1,1):x.arc(d*17,-474,5.5,0,7);x.fill()
        x.set_line_width(5)
        if muka==1:x.arc(0,-462,17,.35,math.pi-.35)
        elif muka==2:x.arc(0,-436,14,math.pi+.4,-.4)
        else:x.arc(0,-447,8,0,7)
        x.stroke()
    x.restore()
def bukit(x,c=(4,4,10),y=1180):x.move_to(-10,y+70);x.curve_to(250,y-30,760,y-45,1090,y+50);x.line_to(1090,1410);x.line_to(-10,1410);x.close_path();rona(x,c);x.fill()
def tutup(fr,y=1400):fr[y:]=fr[y-1:y];return fr
# ---------- 1: Matahari besar, kaus dikibaskan
def s1(u,kuat=1):
    fr=G.matahari2(33+u*.6,540,800,400+5*u,1);n=u*5;j=(8+20*kuat)*abs(math.sin(n*.9))
    def f(x):
        bukit(x);orang(x,530,1152,1,((-112,-415),(-136,-510-14*math.sin(n))),((116,-400),(172,-505)),lompat=j);kaus(x,530+172,1152-505-j-6,.16+.10*math.sin(n),1,u);garis(x,[(530+166,1152-490-j),(530+174,1152-520-j)],34,(9,5,8))
    return tutup(lukis(fr,f))
# ---------- 2: orbit tampak atas, lonjong aslinya (e = 0,0167)
OX,OY,OR=540,720,232;EK=.0167
def posisi(th):r=OR*(1-EK**2)/(1+EK*math.cos(th));f=OR*EK;return OX-f-0+(-r*math.cos(th)),OY+r*math.sin(th),f
def s2(u,k=1.,kartu=(1,1),beda=1):       # k: 0 perihelion -> 1 aphelion
    fr=g.ruang(u);f_=OR*EK;sx=OX-f_
    T=np.linspace(0,2*np.pi,241);P=[posisi(t)[:2] for t in T];cv2.polylines(fr,[np.int32(np.array(P)*16)],True,(110,126,170),4,cv2.LINE_AA,4)
    g.titik(fr,sx,OY,(255,150,50),2.9+.15*math.sin(u*2.4),.8,0);n_=int(208+6*math.sin(u*2.4));m=cv2.resize(SUN(),(n_,n_),interpolation=cv2.INTER_AREA);m=cv2.warpAffine(m,cv2.getRotationMatrix2D((n_/2,n_/2),u*5,1),(n_,n_));y0,x0=int(OY-n_/2),int(sx-n_/2);fr[y0:y0+n_,x0:x0+n_]=np.maximum(fr[y0:y0+n_,x0:x0+n_],m)
    th=math.pi*k;x,y,_=posisi(th)
    if 0<k<=1:cv2.polylines(fr,[np.int32(np.array([posisi(t)[:2] for t in np.linspace(0,th,max(2,int(120*k)))])*16)],False,GOLD,7,cv2.LINE_AA,4)
    for a,c,v in((0,GOLD,kartu[0]),(math.pi,BI,kartu[1])):
        if v>.02:
            p=posisi(a);o=fr.copy();g.line(o,sx+(-80 if a==0 else 80),OY,p[0]+(34 if a==0 else -34),p[1],c,5);cv2.addWeighted(o,v,fr,1-v,0,fr);g.ell(fr,p[0],p[1],38,38,c,4,v)
    L_=math.hypot(x-sx,y-OY);ux,uy=(x-sx)/L_,(y-OY)/L_       # cahaya mengalir dari Matahari ke Bumi
    for i in range(4):
        q_=(u*.55+i/4)%1;d=78+(L_-78-34)*q_;cv2.circle(fr,(int((sx+ux*d)*8),int((OY+uy*d)*8)),int(56*math.sin(math.pi*q_))+1,(255,240,190),-1,cv2.LINE_AA,3)
    g.titik(fr,x,y,(90,150,255),1.0,.5,0);g.bola(fr,'bumi',x,y,26)
    for cx,c,v,T_ in((275,GOLD,kartu[0],('PERIHELION','PALING DEKAT','3 JANUARI','147,1 juta km')),(805,BI,kartu[1],('APHELION','PALING JAUH','5 JULI','152,1 juta km'))):
        if v>.02:
            o=fr.copy();rr=(cx-240,1002,cx+240,1196);cv2.rectangle(o,rr[:2],rr[2:],(18,24,48),-1);cv2.rectangle(o,rr[:2],(rr[2],1010),c,-1);cv2.addWeighted(o,v*.94,fr,1-v*.94,0,fr)
            for s,yy,z,cc in((T_[0],1046,54,c),(T_[1],1098,34,WHITE),(T_[2]+' • '+T_[3],1152,30,(214,222,240))):g.tulis(fr,s,cx,yy,v,z,cc)
    return fr
@lru_cache(None)
def SUN():return G.matahari2(33,540,800,300,1)[800-540:800+540,0:1080]
# ---------- 3: Eropa musim dingin
_r=np.random.default_rng(5);SJ=np.stack([_r.uniform(0,W,260),_r.uniform(0,1300,260),_r.uniform(3,9,260),_r.uniform(0,7,260)],1)
@lru_cache(None)
def LANGITDINGIN():return g.gr([(0,(44,62,104)),(700,(122,150,192)),(1050,(206,216,232)),(H,(206,216,232))]).clip(0,255).astype(np.uint8)
@lru_cache(None)
def DASAR3():
    fr=LANGITDINGIN().copy();yy,xx=np.mgrid[0:1400,0:W].astype(np.float32);d=np.hypot(xx-820,yy-640);I=(255*np.exp(-np.clip(d-62,0,None)/70))[...,None]*np.array([1,.93,.72])*.8
    fr[:1400]=(255-(255-fr[:1400].astype(np.float32))*(255-I)/255).clip(0,255).astype(np.uint8);cv2.circle(fr,(820,640),62,(255,246,214),-1,cv2.LINE_AA)
    return fr
def s3(u):
    fr=DASAR3().copy()
    def f(x):
        for i,(a,h) in enumerate(((40,210),(150,290),(300,230),(900,250),(1030,310))):
            for k in range(3):x.move_to(a,1120-h+k*h*.22);x.line_to(a-h*(.18+.09*k),1120-h*.50+k*h*.25);x.line_to(a+h*(.18+.09*k),1120-h*.50+k*h*.25);x.close_path();rona(x,(66+i*4,92,118));x.fill()
        bukit(x,(240,245,252),1120)
        # rumah
        x.rectangle(120,905,250,215);rona(x,(150,84,66));x.fill();x.move_to(90,912);x.line_to(245,790);x.line_to(400,912);x.close_path();rona(x,(246,249,255));x.fill()
        for a in(155,270):x.rectangle(a,965,60,66);rona(x,(255,214,120));x.fill()
        h=6*math.sin(u*20)*.6;orang(x,620+h*.5,1150,1,((-104,-300),(-20+h,-278)),((104,-300),(24+h,-268)),kulit=(244,206,176),celana=(44,54,86),jaket=(206,62,58),syal=(250,202,84),muka=3,topi=(52,96,158),leb=1.28)
    fr=lukis(fr,f)
    for a,b,r,p in SJ:cv2.circle(fr,(int((a+18*math.sin(u*1.1+p))*8),int(((b+u*(40+r*16))%1300)*8)),int(r*8),(255,255,255),-1,cv2.LINE_AA,3)
    return tutup(fr,1330)
# ---------- 4: Bumi miring 23,5 derajat
@lru_cache(None)
def TEK():
    d=np.load('ph/peta.npz');m=np.zeros((360,720),np.float32);n=m.copy();i=((90-d['la'])*2).astype(int).clip(0,359);j=((d['lo']+180)*2).astype(int).clip(0,719);np.add.at(m,(i,j),(d['jenis']>0)*1.);np.add.at(n,(i,j),1.);return cv2.GaussianBlur(np.where(n>0,m/np.maximum(n,1),0).astype(np.float32),(0,0),.6)
def bumi(fr,cx,cy,R,lon,miring):        # Matahari di kiri; kutub utara condong ke kanan (menjauh)
    x0,x1,y0,y1=int(cx-R-30),int(cx+R+30),int(cy-R-30),int(cy+R+30);v,u=np.mgrid[y0:y1,x0:x1].astype(np.float32);u=(u-cx)/R;v=-(v-cy)/R;q=u*u+v*v;z=np.sqrt(np.clip(1-q,0,1));a=miring
    X=u*math.cos(a)-v*math.sin(a);Y=u*math.sin(a)+v*math.cos(a);la=np.degrees(np.arcsin(Y.clip(-1,1)));lo=np.degrees(np.arctan2(X,z))+lon
    t=cv2.remap(TEK(),((lo+180)%360*2).astype(np.float32),((90-la)*2).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[...,None]
    es=np.clip((np.abs(la)-np.where(la>0,66,68))/5,0,1)[...,None];c=np.array([22,74,150])*(1-t)+np.array([74,150,84])*t;c=c*(1-es)+np.array([236,244,252])*es
    s=np.clip((-u*.97+z*.24)/.20+.5,0,1)[...,None]*(.45+.65*np.clip(-u*.9+z*.45,0,1)[...,None])+.10;c=c*s+np.array([90,150,255])*(np.clip(1-z,0,1)**3)[...,None]*.55
    al=np.clip((1-np.sqrt(q))*R+.5,0,1)[...,None];fr[y0:y1,x0:x1]=(fr[y0:y1,x0:x1]*(1-al)+c.clip(0,255)*al).astype(np.uint8)
def s4(u,lab=(1,1),mir=1.,bdg=1):
    fr=g.ruang(u);S=G.matahari2(33+u,-330,770,520,1);fr=np.maximum(fr,S);cx,cy,R=640,770,255;a=math.radians(23.5)*mir
    for k in range(5):      # sinar
        y=cy-210+k*105;o=(u*90)%60;x0=250;xe=cx-math.sqrt(max(0,R*R-(y-cy)**2))-26
        for x in np.arange(x0+o-60,xe-22,60):
            if x>x0-10:g.line(fr,x,y,min(x+34,xe),y,(255,206,110),6)
        for d in(-1,1):g.line(fr,xe,y,xe-18,y+d*13,(255,206,110),6)
    p=lambda r:(cx+r*math.sin(a),cy-r*math.cos(a));g.line(fr,*p(-R-62),*p(R+62),WHITE,7);bumi(fr,cx,cy,R,150-u*4,a)
    b=lambda t,r:(cx+r*math.sin(t),cy-r*math.cos(t));y=cy-R-100
    while y<cy-R-8:g.line(fr,cx,y,cx,y+14,(170,186,220),4);y+=26
    mir>.05 and cv2.ellipse(fr,(cx,cy),(R+78,R+78),0,-90,-90+math.degrees(a),GOLD,6,cv2.LINE_AA);g.tulis(fr,'23,5°',cx+288,cy-R+6,e((mir-.5)/.5),62,GOLD)
    g.tulis(fr,'UTARA: MENJAUH',800,1095,lab[1],38,BI);g.tulis(fr,'SELATAN: CONDONG KE MATAHARI',640,1152,lab[0],38,GOLD)
    if bdg>.01:
        la,lo=math.radians(-6.9),math.radians(107.6-(150-u*4));X,Y=math.cos(la)*math.sin(lo),math.sin(la);bx,by=cx+R*(X*math.cos(a)+Y*math.sin(a)),cy-R*(-X*math.sin(a)+Y*math.cos(a))
        k=(u*.9)%1;g.ell(fr,bx,by,14+34*k,14+34*k,MR,4,bdg*(1-k));o=fr.copy();cv2.circle(o,(int(bx*8),int(by*8)),11*8,(255,255,255),-1,cv2.LINE_AA,3);cv2.circle(o,(int(bx*8),int(by*8)),7*8,(235,70,50),-1,cv2.LINE_AA,3);cv2.addWeighted(o,bdg,fr,1-bdg,0,fr);g.tulis(fr,'BANDUNG',bx+10,by+46,bdg,32,WHITE)
    return fr
# ---------- 5: kelamaan jemuran
@lru_cache(None)
def PANTAI():return g.gr([(0,(30,120,200)),(860,(150,214,240)),(861,(24,140,170)),(985,(70,190,200)),(1000,(246,222,170)),(H,(226,190,130))]).clip(0,255).astype(np.uint8)
def surya(x,cx,cy,r,t):
    for k in range(12):
        a=k*math.pi/6+t*.3;garis(x,[(cx+math.cos(a)*(r+24),cy+math.sin(a)*(r+24)),(cx+math.cos(a)*(r+58+8*math.sin(t*4+k)),cy+math.sin(a)*(r+58+8*math.sin(t*4+k)))],15,(255,222,96))
    x.arc(cx,cy,r,0,7);rona(x,(255,222,96));x.fill()
def s5(u,q=1.,jam=1):
    fr=PANTAI().copy();k=tuple(np.array([222,166,122])*(1-q)+np.array([232,84,66])*q)
    def f(x):
        surya(x,790,590,78,u);x.save();x.translate(540,1165);x.scale(1.5,.16);x.arc(0,0,100,0,7);x.restore();rona(x,(150,110,60),.35);x.fill()
        orang(x,540,1160,1.12,((-118,-300),(-50,-236)),((118,-300),(50,-236)),kulit=k,celana=(40,86,160),muka=2 if q>.5 else 1)
        if q>.4:
            for i in range(3):          # uap
                a=440+i*100;y=560-((u*50+i*30)%60);rona(x,(255,255,255),.75*(1-((u*50+i*30)%60)/60));x.set_line_width(9);x.move_to(a,y);x.curve_to(a+22,y-22,a-22,y-44,a,y-66);x.stroke()
        if jam:
            x.arc(215,640,92,0,7);rona(x,(252,250,244));x.fill_preserve();rona(x,(26,32,54));x.set_line_width(12);x.stroke()
            for i in range(12):a=i*math.pi/6;garis(x,[(215+72*math.cos(a),640+72*math.sin(a)),(215+78*math.cos(a),640+78*math.sin(a))],6,(26,32,54))
            m=u*1.6;h=-math.pi/2+m/12
            garis(x,[(215,640),(215+40*math.cos(h),640+40*math.sin(h))],11,(26,32,54));garis(x,[(215,640),(215+62*math.cos(m-math.pi/2),640+62*math.sin(m-math.pi/2))],8,(220,70,56))
    return lukis(fr,f)
# ---------- 6: panas atau hujan
@lru_cache(None)
def DUA():
    a=g.gr([(0,(36,140,214)),(1060,(170,222,244)),(1061,(122,186,92)),(H,(84,150,70))]);b=g.gr([(0,(40,50,70)),(1060,(112,126,148)),(1061,(70,104,82)),(H,(48,78,62))]);a[:,540:]=b[:,540:];return a.clip(0,255).astype(np.uint8)
HJN=_r.uniform(0,1,(90,3))
def s6(u,v=(1,1)):
    fr=DUA().copy();n=u*5
    def f(x):
        x.save();x.rectangle(0,0,540,1400);x.clip();surya(x,130,560,62,u);orang(x,290,1150,.92,((-112,-415),(-136,-510-12*math.sin(n))),((112,-300),(64,-236)),kulit=(214,150,106),celana=(40,86,160),muka=1);x.restore()
        x.save();x.rectangle(540,0,540,1400);x.clip()
        for a,b,r in((640,540,50),(715,518,62),(800,526,60),(880,512,66),(965,536,52)):x.arc(a,b,r,0,7);rona(x,(150,160,180));x.fill()
        x.rectangle(600,530,400,60);x.fill();rona(x,(190,214,246),.75);x.set_line_width(5)
        for a,b,c in HJN:
            X=540+a*560;Y=600+((b+u*1.5)%1)*560;
            if abs(X-800)<178 and Y>660:continue
            x.move_to(X,Y);x.line_to(X-7,Y+34);x.stroke()
        orang(x,800,1150,.92,((-90,-290),(-30,-236)),((70,-300),(60,-390)),kulit=(214,150,106),celana=(60,64,90),jaket=(244,190,64),muka=1,leb=1.15)
        garis(x,[(858,815),(858,630)],10,(40,44,60));x.move_to(640,690);x.curve_to(670,560,980,560,1020,690);[x.curve_to(1020-95*k-20,668,1020-95*k-75,668,1020-95*(k+1),690) for k in range(4)];rona(x,(222,70,76));x.fill();garis(x,[(858,815),(858,700)],10,(40,44,60));x.restore()
        rona(x,(255,255,255));x.rectangle(537,440,6,760);x.fill()
    fr=lukis(fr,f);g.blit(fr,g.spr('PANAS',54,(255,214,110),bg=205),270,1128+80,v[0]);g.blit(fr,g.spr('HUJAN',54,BI,bg=205),810,1128+80,v[1]);return fr

# ---------- Bandung: hujan reda, awan menyingkir, sinar sampai ke tanah
@lru_cache(None)
def LB(c):return g.gr([(0,(62,76,100)),(900,(138,152,172)),(H,(138,152,172))] if c==0 else [(0,(22,112,206)),(900,(160,216,244)),(H,(160,216,244))]).astype(np.float32)
AW=[(150,600,1.15,-1),(430,560,1.35,-1),(700,590,1.3,1),(950,560,1.2,1),(560,660,1.1,1),(280,690,1.0,-1),(840,690,1.05,1)]
def awan(x,cx,cy,s,c,a=1):
    x.save();x.translate(cx,cy);x.scale(s,s);rona(x,c,a)
    for p,q_,r_ in((-95,10,44),(-42,-22,60),(28,-30,66),(92,4,48)):x.new_sub_path();x.arc(p,q_,r_,0,7)
    x.fill();x.rectangle(-100,0,196,52);x.fill();x.restore()
def s8(u,hj,aw,sn):            # hj hujan 1..0, aw awan menutup 1..0, sn sinar 0..1
    fr=(LB(0)*aw+LB(1)*(1-aw)).clip(0,255).astype(np.uint8);n=u*5
    def f(x):
        if sn>.01:
            for k in range(7):
                a=math.radians(50+k*13.5)+.02*math.sin(u*2+k);x.move_to(540,610);x.line_to(540+1100*math.cos(a-.045),610+1100*math.sin(a-.045));x.line_to(540+1100*math.cos(a+.045),610+1100*math.sin(a+.045));x.close_path();rona(x,(255,236,150),.34*sn);x.fill()
        if aw<.97:x.push_group();surya(x,540,610,84,u);x.pop_group_to_source();x.paint_with_alpha(min(1,(1-aw)*1.6))
        x.move_to(-10,1010);x.line_to(130,930);x.line_to(310,838);x.line_to(520,832);x.line_to(600,862);x.line_to(820,960);x.line_to(1090,900);x.line_to(1090,1400);x.line_to(-10,1400);x.close_path();rona(x,tuple(int(a*aw+b*(1-aw)) for a,b in zip((84,98,120),(70,128,150))));x.fill()
        rr=np.random.default_rng(9)
        for i in range(15):
            a=i*76-20;h=rr.uniform(70,190);w=rr.uniform(56,78);c=tuple(int(v*(1-.28*aw)) for v in ((214,120,84),(238,200,140),(120,150,176),(226,226,216))[i%4]);rona(x,c);x.rectangle(a,1120-h,w,h);x.fill()
            if h<120:x.move_to(a-8,1120-h);x.line_to(a+w/2,1120-h-36);x.line_to(a+w+8,1120-h);x.close_path();rona(x,(168,72,54));x.fill()
            else:
                rona(x,(60,76,104),.8)
                for p in range(2):
                    for q_ in range(int(h//38)-1):x.rectangle(a+12+p*(w/2-4),1120-h+14+q_*36,14,18)
                x.fill()
        bukit(x,(64,132,74),1130)
        orang(x,540,1165,.72,((-104,-330+70*(1-sn)),(-26-60*(1-sn),-452+216*(1-sn))),((112,-300),(64,-236)),kulit=(214,150,106),celana=(44,54,86),jaket=(240,240,246),muka=3 if sn>.5 else 1)
        for cx,cy,s_,d in AW:awan(x,cx+d*(1-aw)*760+8*math.sin(u+cx),cy,s_,tuple(int(p*aw+q_*(1-aw)) for p,q_ in zip((128,138,158),(250,252,255))))
        if hj>.01:
            rona(x,(206,224,248),.8*hj);x.set_line_width(5)
            for a,b,c in HJN:
                X=a*1100;Y=700+((b+u*1.5)%1)*470;x.move_to(X,Y);x.line_to(X-7,Y+34)
            x.stroke()
    return tutup(lukis(fr,f))
