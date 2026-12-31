import sys,os,json,subprocess
D_=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.chdir(D_);import importlib.util as U
q=U.spec_from_file_location('bhf','bh/film.py');F=U.module_from_spec(q);q.loader.exec_module(F)
g=F.g;G=g.G;np,cv2,math,Image,lru_cache,e,win,W,H,GOLD,WHITE=F.np,F.cv2,F.math,F.Image,F.lru_cache,F.e,F.win,F.W,F.H,F.GOLD,F.WHITE
BIRU=(150,205,255);HIJAU=(150,235,170);MERAH=(255,150,130);UN=F.UN;ND=60.8;KG=json.load(open('kb/kata.json'))
PAKSA={('yang',2),('Bumi',4),('sampai',12),('tinggal',13),('cuma',17),('kalau',21),('nggak',23),('cahaya',23),('jaraknya',35),('jadi',36),('kayak',40),('siang',44),('pelan-pelan',48),('nggak',52),('kurang',54),('atau',57)}
ch=[];cur=[]
def fl():
    global cur
    if cur:ch.append((cur[0][2],cur[-1][3],' '.join(q[1] for q in cur),[q[2] for q in cur],0));cur=[]
for q in KG:
    if cur and ((q[1],int(q[2])) in PAKSA or cur[0][0]!=q[0] or cur[-1][1][-1] in '.?'):fl()
    cur.append(q)
fl();G.CHG[:]=ch
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
def bumi(fr,x,y,r):g.titik(fr,x,y,(90,150,255),r/26,.5,0);g.bola(fr,'bumi',x,y,r)
def lingkar(fr,cx,cy,a,b,u0,u1,al=.55):
    p=np.int32([[8*(cx+a*math.cos(u)),8*(cy+b*math.sin(u))] for u in np.linspace(u0,u1,91)]);o=fr.copy();cv2.polylines(o,[p],False,(120,140,190),3,cv2.LINE_AA,3);fr[:]=cv2.addWeighted(o,al,fr,1-al,0)
def jejak(fr,cx,cy,a,b,th,sp,n=60,sisi=0):
    for i in range(n):
        u=th-i/n*sp;s=math.sin(u)
        if sisi and s*sisi<0:continue
        k=(1-i/n)**1.5;x,y=cx+a*math.cos(u),cy+b*s;c=fr[min(H-1,max(0,int(y))),min(W-1,max(0,int(x)))].astype(float);cv2.circle(fr,(int(x*8),int(y*8)),int(8*(1+6*k)),tuple(int(v) for v in c*(1-k*.8)+np.array([110,170,250])*k*.8),-1,cv2.LINE_AA,3)
OA,OB,OY=475,170,760
def sistem(fr,th,Rm,rb=46):            # orbit miring: separuh belakang tertutup benda pusat
    b=fr.copy();lingkar(b,540,OY,OA,OB,math.pi,2*math.pi);jejak(b,540,OY,OA,OB,th,1.5,sisi=-1);x,y=540+OA*math.cos(th),OY+OB*math.sin(th)
    if math.sin(th)<0:bumi(b,x,y,rb)
    if Rm>1:
        x0,x1,y0,y1=int(540-Rm-3),int(540+Rm+4),int(OY-Rm-3),int(OY+Rm+4);m=np.clip(Rm+.5-np.hypot(XX[y0:y1,x0:x1]-540,YY[y0:y1,x0:x1]-OY),0,1)[...,None];b[y0:y1,x0:x1]=(b[y0:y1,x0:x1]*(1-m)+fr[y0:y1,x0:x1]*m).astype(np.uint8)
    lingkar(b,540,OY,OA,OB,0,math.pi);jejak(b,540,OY,OA,OB,th,1.5,sisi=1)
    if math.sin(th)>=0:bumi(b,x,y,rb)
    return b,(x,y)
MSK=1-np.clip((np.hypot((XX-540)/330,(YY-OY)/360)-.62)/.36,0,1)**1.3
def bh(t,s=.62,cy=OY):                 # piringan memudar ke tepi
    k=s/.62;m=MSK if abs(k-1)<1e-3 and cy==OY else cv2.warpAffine(MSK,np.float32([[k,0,540-540*k],[0,k,cy-OY*k]]),(W,H));return np.maximum(cv2.multiply(F.lubang(t,0,s,cy),cv2.merge([m]*3),dtype=cv2.CV_8U),F.ruang(t))
TH=lambda t:.35+.33*t
def judul(fr,s,a,z=80,c=WHITE):g.big(fr,s,236,a,z,c)
def s1(t):
    q=e((t-1.55)/.5);p=min(1,max(0,(t-2.12)/.42))
    if t<2.1:R=300*(1-q)+4;fr=G.matahari2(10+t,540,OY,max(R,8),1-q*.6);Rm=R
    else:
        s=.62*max(.02,1-(1-p)**3+.12*math.sin(p*math.pi));fr=bh(8+t,s) if p<1 else bh(8+t);Rm=170*min(1,s/.62)
    fr,(x,y)=sistem(fr,TH(t),Rm)
    k=math.exp(-((t-2.12)/.13)**2)
    if k>.01:g.titik(fr,540,OY,(225,220,255),3+2*k,k,0);fr=cv2.addWeighted(fr,1,np.full_like(fr,255),.10*k,0)
    v=win(t,4.5,7.4,.25)
    if v>0:                            # panah tanya: belum memberi jawaban
        o=fr.copy();dx,dy=540-x,OY-y;l=math.hypot(dx,dy);ux,uy=dx/l,dy/l
        for i in range(3):
            u=((t*1.1+i/3)%1);px,py=x+ux*(66+u*(l-66-185)),y+uy*(66+u*(l-66-185));w=math.sin(u*math.pi)
            for c_,h in(((0,0,0),15),(GOLD,8)):
                for sg in(-1,1):g.line(o,px,py,px-ux*24*w+sg*uy*22*w,py-uy*24*w-sg*ux*22*w,c_,max(1,int(h*w)))
        fr=cv2.addWeighted(o,v,fr,1-v,0);g.tulis(fr,'?',x+62,y-62,v,84,GOLD)
    judul(fr,'BUMI KESEDOT NGGAK?',win(t,-1,5.95,.2));judul(fr,'TEBAK DULU!',win(t,6.1,7.75,.18),104,GOLD);return fr
def s2a(t):
    fr=bh(8+t,.62+.42*e((t-7.7)/2.2),OY+30*e((t-7.7)/2.2));judul(fr,'BLACK HOLE ITU APA?',win(t,8.3,10.35,.25),80);return fr
@lru_cache(None)
def KM(v):return g.spr(v,64,GOLD)
def s2b(t):
    q=max(0,min(1,(t-11.7)/3.1));q=q*q*(3-2*q);R=330*math.exp(math.log(10/330)*q);fr=G.matahari2(10+t,540,790,R,1) if R>14 else F.ruang(t)
    for i in range(0,60,2):
        a0,a1=i/60*6.283,(i+1)/60*6.283;g.line(fr,540+330*math.cos(a0),790+330*math.sin(a0),540+330*math.cos(a1),790+330*math.sin(a1),(120,112,130),3)
    k=e((q-.55)/.4);g.titik(fr,540,790,(255,236,200),1.6,k*(1-e((t-14.85)/.4))*.9,0)
    if t>14.8:u=e((t-14.8)/.4);cv2.circle(fr,(540,790),int(10+26*math.exp(-((t-14.85)/.18)**2)),(255,255,255),-1,cv2.LINE_AA);cv2.circle(fr,(540,790),12,(255,255,255),-1,cv2.LINE_AA);cv2.circle(fr,(540,790),int(9*u),(0,0,0),-1,cv2.LINE_AA)
    v=win(t,11.5,14.9,.25)
    if v>0:
        o=fr.copy();j=8*math.sin(t*16);R_=R+18+j
        for a in(.32,2.82,3.46,5.96):
            c,s=math.cos(a),math.sin(a);L=92
            for w,cl in((15,(0,0,0)),(8,WHITE)):
                g.line(o,540+(R_+L)*c,790+(R_+L)*s,540+R_*c,790+R_*s,cl,w)
                for sg in(-1,1):g.line(o,540+R_*c,790+R_*s,540+(R_+28)*c-sg*20*s,790+(R_+28)*s+sg*20*c,cl,w)
        fr=cv2.addWeighted(o,v,fr,1-v,0)
    km=1392700*math.exp(math.log(6/1392700)*q);km=6 if q>=1 else int(float(f'{km:.3g}'));g.blit(fr,g.spr(f'{km:,} KM'.replace(',','.'),66,GOLD),540,1165,win(t,10.9,99,.25))
    judul(fr,'DIPENCET TERUS',win(t,11.6,14.0,.2),88);judul(fr,'TINGGAL 6 KM',win(t,14.2,16.2,.2),100,GOLD);return fr
def s2c(t):                            # timbangan: Matahari = black hole
    fr=F.ruang(t);u=t-16.0;a=.20*math.exp(-u*1.5)*math.cos(u*5.2);cx,cy=540,640;L=300;ux,uy=math.cos(a),math.sin(a)
    for w,c in((26,(20,24,44)),(14,(170,180,214))):g.line(fr,cx,cy,cx,1090,c,w)
    cv2.ellipse(fr,(cx,1096),(150,22),0,0,360,(170,180,214),-1,cv2.LINE_AA)
    for w,c in((24,(20,24,44)),(13,(205,212,238))):g.line(fr,cx-L*ux,cy-L*uy,cx+L*ux,cy+L*uy,c,w)
    cv2.circle(fr,(cx,cy),20,GOLD,-1,cv2.LINE_AA)
    for sg in(-1,1):
        px,py=cx+sg*L*ux,cy+sg*L*uy;pb=py+300
        for d in(-105,105):g.line(fr,px,py,px+d,pb,(150,160,196),4)
        if sg<0:
            s_=SUN();n=s_.shape[0]//2;x0,y0=int(px)-n,int(pb)-104-n;b=fr[y0:y0+2*n,x0:x0+2*n];b[:]=np.maximum(b,s_)
        else:g.titik(fr,px,pb-26,UN,1.0,.9,0);cv2.circle(fr,(int(px),int(pb)-26),15,(0,0,0),-1,cv2.LINE_AA);cv2.circle(fr,(int(px),int(pb)-26),18,UN,5,cv2.LINE_AA)
        cv2.ellipse(fr,(int(px),int(pb)),(118,30),0,0,180,(205,212,238),-1,cv2.LINE_AA);g.line(fr,px-118,pb,px+118,pb,(235,240,255),6)
    v=e((t-16.4)/.3);g.tulis(fr,'MATAHARI',cx-L,1030,v,40,(255,196,110));g.tulis(fr,'BLACK HOLE',cx+L,1030,v,40,UN);judul(fr,'BERATNYA SAMA',win(t,16.45,20.0,.22),96);return fr
@lru_cache(None)
def SUN():
    a=G.matahari2(12,540,790,100,1)[790-190:790+190,540-190:540+190].copy();d=np.hypot(*(np.mgrid[0:380,0:380]-190.));return (a*np.clip((186-d)/70,0,1)[...,None]).astype(np.uint8)
CX3,CY3,S3,R0=690,790,96,5.35
def _ry():
    R=[]
    for dg in(-46,-39,-33,-28.5,-23,-17,-11,-5.5,0,5.5,11,17,23,28.5,33,39,46):
        al=math.radians(dg);p=np.array([-R0,0.]);v=np.array([math.cos(al),math.sin(al)]);v=v/math.sqrt(1-math.sin(al)**2/R0);h2=(p[0]*v[1]-p[1]*v[0])**2;o=[p.copy()];l=[0.]
        for k in range(6000):
            r=np.hypot(*p)
            if r<1.0 or r>6.4:break
            d=.004*max(r,1);v=v-1.5*h2*p/r**5*d;n=p+v*d;l.append(l[-1]+np.hypot(*(n-p)));p=n;o.append(p.copy())
        R.append((np.array(o)[::3]*S3+[CX3,CY3],np.array(l)[::3],np.hypot(*p)<1.05))
    return R
RY=_ry()
def s3(t):
    fr=F.ruang(t);o=np.zeros_like(fr);kp=[]
    for i,(p,l,m) in enumerate(RY):
        x=max(0,t-21.2-(0 if not m else .15))*2.9;n=int(np.searchsorted(l,x))
        if n<2:continue
        cv2.polylines(o,[(p[:n]*8).astype(np.int32)],False,(232,84,66) if m else (255,205,110),6,cv2.LINE_AA,3)
        if n<len(p):kp.append((p[n-1],m))
    fr[446:1125]=cv2.add(fr[446:1125],o[446:1125])
    for (x,y),m in kp:
        if 470<y<1105 and 0<x<W:g.titik(fr,x,y,(255,150,120) if m else (255,230,180),.45,.95)
    cv2.circle(fr,(CX3,CY3),S3,(0,0,0),-1,cv2.LINE_AA);cv2.circle(fr,(CX3,CY3),S3,(255,255,255),4,cv2.LINE_AA)
    X=int(CX3-R0*S3);cy=CY3;cv2.rectangle(fr,(X-135,cy-22),(X-38,cy+22),(86,98,130),-1,cv2.LINE_AA);cv2.fillPoly(fr,[np.int32([[X-40,cy-24],[X,cy-42],[X,cy+42],[X-40,cy+24]])],(150,164,200),cv2.LINE_AA);g.titik(fr,X+4,cy,(255,235,190),1.1,e((t-21.0)/.2),0)
    g.tulis(fr,'SENTER',118,cy+85,1,34);g.tulis(fr,'BLACK HOLE',CX3,CY3,e((t-26.5)/.3),28);g.tulis(fr,'JAUH: LOLOS',330,1165,e((t-22.6)/.3),40,GOLD);g.tulis(fr,'DEKAT: KETELAN',760,1165,e((t-23.0)/.3),40,MERAH);judul(fr,'CAHAYA PUN KETARIK',win(t,23.4,28.2,.22),82);return fr
def s4(t):
    fr=F.ruang(t);th=-2.2+.42*(t-28.3);cx,cy,a,b=540,808,450,276;lingkar(fr,cx,cy,a,b,0,2*math.pi);jejak(fr,cx,cy,a,b,th,min(5.6,.42*(t-28.3)+.4),130);x,y=cx+a*math.cos(th),cy+b*math.sin(th)
    v=win(t,34.2,38.9,.25)
    if v>0:
        o=fr.copy();n=16
        for i in range(n):
            if i%2==0:u0,u1=.07+i/n*.78,.07+(i+1)/n*.78;g.line(o,cx+(x-cx)*u0,cy+(y-cy)*u0,cx+(x-cx)*u1,cy+(y-cy)*u1,GOLD,5)
        fr=cv2.addWeighted(o,v*.9,fr,1-v*.9,0)
    g.titik(fr,cx,cy,UN,.9,.8,0);cv2.circle(fr,(cx,cy),11,(0,0,0),-1,cv2.LINE_AA);cv2.circle(fr,(cx,cy),14,UN,4,cv2.LINE_AA);bumi(fr,x,y,64);g.tulis(fr,'BLACK HOLE',cx,cy+58,win(t,28.9,34.1,.3)+win(t,39.0,99,.3),34,UN)
    k=e((t-29.9)/.2)*(1-e((t-31.9)/.25));g.tulis(fr,'?',x+82,y-78,k,96,GOLD)
    judul(fr,'BUMI GIMANA?',win(t,29.3,31.4,.2),96);judul(fr,'NGGAK KESEDOT!',win(t,32.3,38.9,.18),100,HIJAU);judul(fr,'BUMI TETAP MUTER',win(t,39.1,41.9,.2),88,HIJAU)
    g.tulis(fr,'BERAT SAMA',300,1165,win(t,34.3,41.8,.25),46);g.tulis(fr,'JARAK SAMA',780,1165,win(t,35.4,41.8,.25),46);return fr
SI=g.gr([(0,(70,150,226)),(900,(140,200,240)),(1500,(236,232,206)),(H,(236,232,206))]).clip(0,255).astype(np.uint8);MA=g.gr([(0,(4,6,16)),(900,(8,12,30)),(1500,(20,24,48)),(H,(20,24,48))]).clip(0,255).astype(np.uint8)
def kota(fr,mal):
    r_=np.random.default_rng(8);x=-20
    while x<W:
        w=int(r_.integers(80,150));h=int(r_.integers(180,520));cv2.rectangle(fr,(x,1290-h),(x+w,1920),(16,20,38) if mal else (70,92,128),-1)
        for i in range(x+16,x+w-20,30):
            for j in range(1290-h+22,1240,42):on=r_.random()<.45;cv2.rectangle(fr,(i,j),(i+14,j+20),((255,206,120) if on else (30,36,60)) if mal else (150,176,206),-1)
        x+=w+int(r_.integers(4,16))
g.titik(SI,300,640,(255,240,200),3.2,1,0);cv2.circle(SI,(300,640),62,(255,252,232),-1,cv2.LINE_AA);g.bintang(MA,1.,4);kota(SI,0);MB=MA.copy();kota(MA,1);kota(MB,0)
LAMPU=(MA.astype(int)-0);MD=MA.copy();_m=(MA[...,0]>200)&(MA[...,2]<140);MD[_m]=(30,36,60)
def s5a(t):
    x=(W+20)*(1-e((t-45.0)/1.5));m=g.mix(MD,MA,e((t-46.3)/.5));fr=F.belah(SI,m,x,0)
    if 4<x<W-4:fr[:,int(x)-3:int(x)+3]=255
    judul(fr,'8 MENIT KEMUDIAN',win(t,43.4,47.3,.22),92);return fr
_r=lambda s,n:cv2.resize(np.random.default_rng(s).random((n,n)).astype(np.float32),(H,H),interpolation=cv2.INTER_CUBIC)[:,:W]
NS=.55*_r(3,40)+.45*_r(5,150);RD=300
def _es():
    z=np.clip(1-(((XX-540)*.55+(YY-790)*.75)/RD+.25),.25,1);r=_r(9,26);c=np.exp(-(np.abs(r-.5)/.018)**1.0)*.30;return (np.array([214,236,255],np.float32)*((.52+.62*z)*(.82+.25*NS)*(1-c))[...,None]).clip(0,255)
ES=_es();CK=np.clip(RD+.5-np.hypot(XX-540,YY-790),0,1);BF=-(YY-790)/RD
def s5b(t):
    fr=F.ruang(t);bumi(fr,540,790,RD);p=e((t-47.7)/2.9);d=np.abs(BF);k=np.clip((d-(1.25-1.6*p)+.55*(NS-.5))*6,0,1)*CK*.96
    y0,y1=480,1100;fr[y0:y1]=(fr[y0:y1]*(1-k[y0:y1,:,None])+ES[y0:y1]*k[y0:y1,:,None]).astype(np.uint8);cv2.circle(fr,(540,790),RD,tuple(int(a+(b-a)*p) for a,b in zip((120,170,240),(205,232,255))),4,cv2.LINE_AA)
    r_=np.random.default_rng(6)
    for i in range(46):
        x=(r_.random()*W+30*math.sin(t*.7+i))%W;y=(r_.random()*760+t*(26+30*r_.random()))%760+440;a=p*(.35+.5*r_.random());z=int(r_.integers(2,6));c=fr[int(min(y,H-1)),int(x)].astype(float);cv2.circle(fr,(int(x),int(y)),z,tuple(int(v) for v in c*(1-a)+235*a),-1,cv2.LINE_AA)
    judul(fr,'BUMI MEMBEKU',win(t,49.3,51.4,.22),108,BIRU);return fr
def s6(t):
    fr=G.matahari2(10+t-ND,540,OY,300,1);fr,_=sistem(fr,TH(t-ND),300);judul(fr,'KURANG BERAT',win(t,54.5,56.0,.2),104);judul(fr,'TIM MANA TADI?',win(t,56.25,60.1,.2),100);judul(fr,'BUMI KESEDOT NGGAK?',e((t-60.3)/.3))
    for s,x,c,a in(('KESEDOT',290,MERAH,57.1),('AMAN',790,HIJAU,58.45)):
        v=win(t,a,60.3,.2)
        if v>0:g.blit(fr,g.spr(s,50+int(10*math.exp(-((t-a-.15)/.14)**2)),c,bg=205),x,1130,v)
    return fr
AD=[(s1,0,7.75,0),(s2a,7.75,10.3,.4),(s2b,10.3,16.05,.35),(s2c,16.05,20.1,.35),(s3,20.1,28.3,.4),(s4,28.3,42.05,.45),(s5a,42.05,47.35,.65),(s5b,47.35,51.3,.4),(s6,51.3,99,.4)]
INF=[(-1,1.9,'ILUSTRASI • TIDAK BERSKALA'),(2.3,10.2,'SIMULASI • BLACK HOLE DIPERBESAR'),(10.7,15.9,'HITUNGAN: 4GM/c² = 5,9 KM • TITIK DIPERBESAR'),(16.4,20.0,'ILUSTRASI • BERAT = MASSA'),(20.5,28.2,'SIMULASI • JALUR CAHAYA DIHITUNG'),(28.7,41.9,'ILUSTRASI • TIDAK BERSKALA • SUMBER: NASA'),(42.4,47.2,'ILUSTRASI • CAHAYA MATAHARI PERLU ±8,3 MENIT KE BUMI'),(47.7,51.2,'ILUSTRASI'),(51.7,60.2,'ILUSTRASI • TIDAK BERSKALA • SUMBER: NASA'),(60.4,99,'ILUSTRASI • TIDAK BERSKALA')]
def frame(t):
    for i,(f,a,b,X) in enumerate(AD):
        if a<=t<b:
            fr=f(t)
            if i and X and t<a+X:fr=g.mix(AD[i-1][0](t),fr,e((t-a)/X))
            break
    G.sub(fr,t)
    for a,b,s in INF:
        v=win(t,a,b,.25)
        if v>0:g.src(fr,s,v)
    return fr
if __name__=='__main__':
    if sys.argv[1]=='cek':
        im=[cv2.resize(frame(float(v))[60:1300],(243,279),interpolation=cv2.INTER_AREA) for v in sys.argv[2:]];im+=[im[0]*0]*(-len(im)%8)
        Image.fromarray(np.vstack([np.hstack(im[i:i+8]) for i in range(0,len(im),8)])).save('kb/cek.png')
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-threads','1','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(frame(n/60).tobytes())
        p.stdin.close();p.wait()
