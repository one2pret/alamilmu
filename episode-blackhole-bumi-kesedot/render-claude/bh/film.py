import sys,os,json,subprocess,ctypes
D_=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,D_);sys.path.insert(0,D_+'/ger');os.chdir(D_)
import importlib.util as U
q=U.spec_from_file_location('bmf','bm/film.py');g=U.module_from_spec(q);q.loader.exec_module(g)
np,cv2,math,Image,lru_cache,e,win,W,H,GOLD,WHITE,ORG=g.np,g.cv2,g.math,g.Image,g.lru_cache,g.e,g.win,g.W,g.H,g.GOLD,g.WHITE,g.ORG
UN=(196,190,255);ND=66.8;KG=json.load(open('bh/kata.json'))
PAKSA={('Kamu',5),('tapi',12),('lima',14),('tahun',15),('muncul',19),('dekat',20),('dibelokkan',21),('ada',26),('ke',30),('harusnya',31),('kelihatannya',43),('kayak',45),('harus',49),('buat',50),('soalnya',53),('nggak',55),('April',59),('kamu',62)}
ch=[];cur=[]
def fl():
    global cur
    if cur:ch.append((cur[0][2],cur[-1][3],' '.join(q[1] for q in cur),[q[2] for q in cur],0));cur=[]
for q in KG:
    if cur and ((q[1],int(q[2])) in PAKSA or cur[0][0]!=q[0] or cur[-1][1][-1] in '.?'):fl()
    cur.append(q)
fl();g.G.CHG[:]=ch
# ---------- black hole gaya film: geometri dihitung sekali, tekstur berputar tiap frame
L=ctypes.CDLL('bh/bh2.so');f_=ctypes.c_float;V=ctypes.c_void_p;BW,BH_,BP=1360,1500,107.5;BX,BY=680,760
P_=lambda a:a.ctypes.data_as(V)
def panggang():
    from concurrent.futures import ThreadPoolExecutor
    o=np.zeros((BH_*BW*4,3),np.float32);b=np.zeros((BH_,BW),np.float32)
    with ThreadPoolExecutor(2) as X:list(X.map(lambda i:L.bake(P_(o),P_(b),BW,BH_,f_(BX),f_(BY),f_(BP),f_(.17),f_(-.25),i,min(BH_,i+20)),range(0,BH_,20)))
    np.save('bh/geo.npy',o);np.save('bh/bin.npy',b)
if not os.path.exists('bh/geo.npy'):panggang()
GEO=np.load('bh/geo.npy');BIN=np.load('bh/bin.npy')
def lubang(t,dop=0,s=1.,cy=800):       # s=1: cincin sebesar foto
    o=np.empty((BH_,BW,3),np.float32);L.shade(P_(GEO),P_(BIN),P_(o),BW,0,BH_,f_(t),f_(dop))
    k=.8*s;M=np.float32([[k,0,540-BX*k],[0,k,cy-BY*k]]);fr=cv2.warpAffine(o,M,(W,H),flags=cv2.INTER_AREA if k<.9 else cv2.INTER_LINEAR,borderValue=(0,0,0))
    b=cv2.GaussianBlur(cv2.resize(fr,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),7);fr=cv2.addWeighted(fr,255,cv2.resize(b,(W,H)),107,0);return cv2.convertScaleAbs(fr)
# ---------- foto EHT (EHT Collaboration, CC BY 4.0), dibesarkan halus
def siap():
    a=cv2.cvtColor(cv2.imread('bh/eht-m87.jpg'),cv2.COLOR_BGR2RGB)[:735].astype(np.float32);a=cv2.GaussianBlur(cv2.resize(a,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC),(0,0),7)
    return (a+np.random.default_rng(1).uniform(-1.2,1.2,a.shape[:2])[...,None]).clip(0,255).astype(np.uint8)
FT=siap();_g=FT.astype(np.float32).sum(2);_g=((_g-_g.min())/(_g.max()-_g.min())*255);FA=np.repeat(_g[...,None],3,2).astype(np.uint8)
def foto(s=1,cx=540,cy=800,im=None):
    k=250/84.3/3*s;return cv2.warpAffine(FT if im is None else im,np.float32([[k,0,cx-639*3*k],[0,k,cy-341*3*k]]),(W,H),flags=cv2.INTER_LINEAR,borderValue=(10,4,2))
def belah(a,b,x,garis=1):              # kiri a, kanan b, batas di x
    x=int(round(x));fr=b.copy() if x<W else a.copy()
    if 0<x<W:fr[:,:x]=a[:,:x]
    if garis and 4<x<W-4:
        fr[448:1195,x-3:x+3]=255;cv2.circle(fr,(x,1195),1,(255,255,255),-1)
        cv2.circle(fr,(x,800),27,(255,255,255),-1,cv2.LINE_AA)
        for s in(-1,1):cv2.fillPoly(fr,[np.int32([[x+s*17,800],[x+s*6,790],[x+s*6,810]])],(30,30,50),cv2.LINE_AA)
    return fr
def ruang(t):fr=np.empty((H,W,3),np.uint8);fr[:]=(7,8,20);g.bintang(fr,.55,t);return fr
T0=lambda t:6+t
# ---------- adegan
def s1(t):
    z=1+.045*e(t/8.6)*(t<20);x=540
    x+=170*(e((t-5.2)/.7)-e((t-5.95)/.95)*2+e((t-7.0)/.8))
    x+=(W+30-540)*e((t-8.45)/.75);x=x if t<11.2 else (W+30)*(1-e((t-11.2)/.9))
    s=z if t<8.45 else 1.045+.05*e((t-8.45)/3)
    a=lubang(T0(t),0,s);fr=belah(a,foto(s if t<11 else 1.045),x)
    v=win(t,-1,8.3,.25);k=1 if t<8.3 else 0
    for n,cx,c,a0,a1 in(('GAYA FILM',270,UN,0,2.6),('FOTO ASLI',810,WHITE,2.75,4.7)):
        g.tulis(fr,n,cx,1130,v*min(1,max(0,((x if cx<540 else W-x)-430)/80)),46+int(10*win(t,a0,a1,.2)),c)
    g.big(fr,'KAMU TIM MANA?',236,v,84);g.big(fr,'TIM FILM',236,win(t,9.0,11.3,.25),112,UN);return fr
def s2(t):
    fr=foto(1.045+.10*e((t-12.1)/6));g.big(fr,'TIM FOTO ASLI',236,win(t,11.95,17.8,.25),100,(255,190,130));g.tulis(fr,'55 JUTA TAHUN CAHAYA',540,1165,win(t,14.7,17.8,.25),56);return fr
SN=62;SX,SY=560,800
def _sinar():
    R=[]
    for b in np.r_[np.arange(-7,-2.9,.5),np.arange(3,7.1,.5),[-2.62,2.62,-2.3,2.3,-1.5,1.5,-.7,.7]]:
        p=np.array([-9.6,b]);v=np.array([1.,0]);h2=(p[0]*v[1]-p[1]*v[0])**2;o=[p.copy()];l=[0]
        for i in range(4000):
            r=np.hypot(*p)
            if r<1 or abs(p[0])>10 or abs(p[1])>11:break
            d=.02*r if r>2 else .012;v=v-1.5*h2*p/r**5*d;q=p+v*d;l.append(l[-1]+np.hypot(*(q-p)));p=q;o.append(p.copy())
        R.append((np.array(o)*[SN,-SN]+[SX,SY],np.array(l),np.hypot(*p)<1.02))
    return R
SR=_sinar();_o=np.random.default_rng(4).permutation(len(SR))
def s3(t):
    fr=ruang(t);o=np.zeros_like(fr);kp=[]
    for i,(p,l,m) in enumerate(SR):
        x=max(0,(t-18.0-.045*_o[i]))*7.0;n=int(np.searchsorted(l,x))
        if n<2:continue
        cv2.polylines(o,[(p[:n]*8).astype(np.int32)],False,(150,84,74) if m else (232,170,84),4,cv2.LINE_AA,3)
        if n<len(p):kp.append(p[n-1])
    fr[446:1188]=cv2.add(fr[446:1188],o[446:1188])
    for x,y in kp:
        if 470<y<1165 and 0<x<W:g.titik(fr,x,y,(255,225,170),.42,.9)
    cv2.circle(fr,(SX,SY),SN,(0,0,0),-1,cv2.LINE_AA);cv2.circle(fr,(SX,SY),SN,(255,225,170),3,cv2.LINE_AA)
    g.tulis(fr,'BLACK HOLE',SX,SY,0,30);g.big(fr,'CAHAYA DIBELOKKAN',236,win(t,20.1,23.7,.25),84);return fr
def s4(t):
    d=.8*e((t-29.4)/3.0);fr=lubang(T0(t),d,1+.05*e((t-24)/9));g.big(fr,'YANG NGGAK ADA DI FILM',236,win(t,26.9,33.7,.25),72,GOLD)
    v=win(t,30.0,33.7,.25);y=1000+10*math.sin(t*5)
    if v>0:
        o=fr.copy()
        for c,w in(((0,0,0),16),(GOLD,8)):
            g.line(o,235,1125,235,y,c,w);g.line(o,235,y,208,y+34,c,w);g.line(o,235,y,262,y+34,c,w)
        fr=cv2.addWeighted(o,v,fr,1-v,0);g.tulis(fr,'GAS MENDEKAT',280,1160,v,44)
    x=(W+30)*(1-e((t-33.85)/.9))
    return fr if t<33.85 else belah(fr,foto(1),x)
def s4b(t):
    fr=foto(1);g.big(fr,'LIHAT BAGIAN BAWAH',236,win(t,36.6,39.7,.25),82);q=e((t-36.95)/.6);v=win(t,36.9,39.7,.25)
    if q>0 and v>0:o=fr.copy();cv2.ellipse(o,(540,985),(285,125),0,-90,-90+360*q,(255,255,255),8,cv2.LINE_AA);fr=cv2.addWeighted(o,v,fr,1-v,0)
    g.tulis(fr,'LEBIH TERANG',540,1160,win(t,38.0,39.7,.25),52);return fr
MB=(400,900,230);TT=(473,866)
@lru_cache(None)
def DON():
    n=560;c=n//2;im=np.zeros((n,n,4),np.uint8);cv2.circle(im,(c,c),260,(24,28,52,255),-1,cv2.LINE_AA);cv2.circle(im,(c,c),262,(255,255,255,255),10,cv2.LINE_AA);cv2.circle(im,(c,c+4),140,(214,150,84,255),92,cv2.LINE_AA);cv2.circle(im,(c,c),140,(244,120,160,255),66,cv2.LINE_AA);r_=np.random.default_rng(2)
    for i in range(30):
        a=i/30*6.28+r_.uniform(-.08,.08);r=r_.uniform(118,162);b=r_.uniform(0,3.14);x,y=c+r*math.cos(a),c+r*math.sin(a);cv2.line(im,(int(x),int(y)),(int(x+18*math.cos(b)),int(y+18*math.sin(b))),[(255,240,120,255),(255,255,255,255),(120,220,255,255)][i%3],9,cv2.LINE_AA)
    return im
def s5a(t):
    fr=ruang(t);g.halo(fr,*MB,.8);g.bola(fr,'bulan1',*MB);q=e((t-42.3)/2.5)
    if q<1:
        s=math.exp(math.log(.012)*q);cx=540+(TT[0]-540)*q;cy=800+(TT[1]-800)*q;ph=foto(s,cx,cy);r=2.0*250*s*(1+3*(1-e(q/.35)))
        d=np.hypot(*(np.mgrid[0:H,0:W].astype(np.float32)-np.float32([cy,cx])[:,None,None]));a=np.clip((r-d)/(r*.45),0,1)[...,None];fr=(fr*(1-a)+ph*a).astype(np.uint8) if q>0 else foto(1)
    k=win(t,44.3,99,.2);
    if k>0:cv2.circle(fr,TT,int(8+16*(1-e((t-44.3)/.5))),GOLD,-1 if t>44.8 else 4,cv2.LINE_AA)
    u=(t-45.3)/.45
    if u>0:
        z=min(1,1-(1-min(u,1))**3+.18*math.sin(min(u,1)*math.pi));x,y=TT[0]+(800-TT[0])*min(1,e(u)),TT[1]+(620-TT[1])*min(1,e(u));r=140*z
        g.line(fr,*TT,x-r*.72,y-r*.68,WHITE,4);g.line(fr,*TT,x+r*.55,y+r*.82,WHITE,4)
        im=DON();n=max(8,int(2*r));a=1.0*math.sin(t*1.6)*8;im=cv2.warpAffine(im,cv2.getRotationMatrix2D((280,280),a,1),(560,560));g.blit(fr,cv2.resize(im,(n,n),interpolation=cv2.INTER_AREA),x,y,1)
    g.big(fr,'KAYAK DONAT DI BULAN',236,win(t,45.4,47.5,.25),70);g.tulis(fr,'±8 CM, DILIHAT DARI BUMI',560,1165,win(t,46.3,47.5,.2),42);return fr
TL=[('CHILE 2',-23.0,-67.8,130,40),('HAWAII 2',19.8,-155.5,30,-48),('MEKSIKO',19.0,-97.3,110,28),('ARIZONA',32.7,-109.9,20,-44),('SPANYOL',37.1,-3.4,-20,-52),('KUTUB SELATAN',-89.9,-45,0,48)];EC=(540,780);ER=325
def pro(la,lo,L0=math.radians(-82),B0=math.radians(-12)):return np.cos(la)*np.sin(lo-L0),np.cos(B0)*np.sin(la)-np.sin(B0)*np.cos(la)*np.cos(lo-L0),np.sin(B0)*np.sin(la)+np.cos(B0)*np.cos(la)*np.cos(lo-L0)
@lru_cache(None)
def GLOB():
    d=np.load([p for p in(os.environ.get('KIT','')+'/peta.npz','../../panduan-render/kit/peta.npz') if os.path.exists(p)][0]);j=d['jenis'];x,y,z=pro(np.radians(d['la']),np.radians(d['lo']));m=(z>0)&(j>0);fr=np.zeros((H,W,3),np.uint8);cx,cy=EC
    cv2.circle(fr,EC,ER,(22,58,120),-1,cv2.LINE_AA);b=np.zeros_like(fr);b[(cy-ER*y[m]).astype(int),(cx+ER*x[m]).astype(int)]=(92,146,100);b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8));k=b.max(2)>0;fr[k]=b[k];fr=cv2.GaussianBlur(fr,(3,3),0)
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32);s=np.clip(1.15-((xx-cx+120)**2+(yy-cy+120)**2)/(ER*1.35)**2*.6,.35,1.1);fr=(fr*s[...,None]).clip(0,255).astype(np.uint8);a=(np.clip(ER+.5-np.hypot(xx-cx,yy-cy),0,1)*255).astype(np.uint8);return np.dstack([fr,a])
def s5b(t):
    fr=ruang(t);G=GLOB();a=G[...,3:]/255.;fr=(fr*(1-a)+G[...,:3]*a).astype(np.uint8);cv2.circle(fr,EC,ER,(140,190,255),4,cv2.LINE_AA)
    Q=[(EC[0]+ER*pro(math.radians(a),math.radians(b))[0],EC[1]-ER*pro(math.radians(a),math.radians(b))[1]) for _,a,b,_,_ in TL];n=0;o=fr.copy()
    for i in range(6):
        for k in range(i):
            q=e((t-49.2-.07*n)/.45);n+=1
            if q>0:x0,y0=Q[i];x1,y1=Q[k];g.line(o,x0,y0,x0+(x1-x0)*q,y0+(y1-y0)*q,GOLD,3)
    fr=cv2.addWeighted(o,.65,fr,.35,0)
    for i,((nm,_,_,dx,dy),(x,y)) in enumerate(zip(TL,Q)):
        u=(t-47.95-.17*i)/.3
        if u>0:
            r=13*(1+.9*max(0,1-u));cv2.circle(fr,(int(x),int(y)),int(r),GOLD,-1,cv2.LINE_AA);cv2.circle(fr,(int(x),int(y)),int(r),(20,20,30),3,cv2.LINE_AA);g.tulis(fr,nm,x+dx,y+dy,e(u),32)
    g.big(fr,'8 TELESKOP JADI SATU',236,win(t,49.4,51.9,.25),78);return fr
def s5c(t):
    s=1+.03*e((t-52)/5);a=foto(s);b=foto(s,im=FA);x=W*1.1*e((t-52.7)/1.2)-(W*1.1-540)*e((t-55.0)/1.2)
    fr=belah(b,a,x) if x>1 else a;g.big(fr,'WARNANYA TAMBAHAN',236,win(t,53.1,57.4,.25),74);g.tulis(fr,'TANPA WARNA',270,1130,win(t,54.0,57.4,.25),44);g.tulis(fr,'DIBERI WARNA',810,1130,win(t,55.9,57.4,.25),44);return fr
def s6(t):
    x=540*e((t-57.7)/1.0);fr=belah(lubang(T0(t-ND),0,1),foto(1),x);v=win(t,58.6,99,.25);g.tulis(fr,'GAYA FILM',270,1130,v,46,UN);g.tulis(fr,'FOTO ASLI',810,1130,v,46)
    g.big(fr,'APRIL 2019',236,win(t,59.1,61.5,.25),104,(255,190,130));g.big(fr,'KECEWA ATAU MERINDING?',236,win(t,63.2,66.2,.25),66);g.big(fr,'KAMU TIM MANA?',236,e((t-66.35)/.35),84);return fr
AD=[(s1,0,12.15,0),(s2,12.15,17.75,0),(s3,17.75,23.75,.5),(s4,23.75,34.8,.5),(s4b,34.8,40.0,0),(s5a,40.0,47.4,.01),(s5b,47.4,51.85,.45),(s5c,51.85,57.5,.45),(s6,57.5,99,.3)]
INF=[(-1,8.3,'KIRI: SIMULASI • KANAN: EHT COLLABORATION, 2019'),(9.0,11.2,'SIMULASI • TIDAK BERSKALA'),(12.0,17.7,'GALAKSI M87 • FOTO: EHT COLLABORATION, 2019'),(18.1,23.6,'SIMULASI • JALUR CAHAYA DIHITUNG'),(24.1,33.8,'SIMULASI • SUMBER: JAMES DKK. 2015'),(34.7,42.4,'FOTO: EHT COLLABORATION, 2019'),(44.3,47.4,'HITUNGAN: 42 MIKRODETIK BUSUR • ILUSTRASI'),(47.8,51.8,'8 TELESKOP DI 6 TEMPAT • SUMBER: ESO, EHT'),(52.2,57.4,'FOTO: EHT COLLABORATION • GELOMBANG RADIO 1,3 MM'),(58.6,99,'KIRI: SIMULASI • KANAN: EHT COLLABORATION, 2019')]
def frame(t):
    for i,(f,a,b,X) in enumerate(AD):
        if a<=t<b:
            fr=f(t)
            if i and X and t<a+X:fr=g.mix(AD[i-1][0](t),fr,e((t-a)/X))
            break
    g.G.sub(fr,t)
    for a,b,s in INF:
        v=win(t,a,b,.25)
        if v>0:g.src(fr,s,v)
    return fr
if __name__=='__main__':
    if sys.argv[1]=='cek':
        im=[cv2.resize(frame(float(v))[60:1760],(243,382),interpolation=cv2.INTER_AREA) for v in sys.argv[2:]];im+=[im[0]*0]*(-len(im)%8)
        Image.fromarray(np.vstack([np.hstack(im[i:i+8]) for i in range(0,len(im),8)])).save('bh/cek.png')
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-threads','1','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(frame(n/60).tobytes())
        p.stdin.close();p.wait()
