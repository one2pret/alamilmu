"""Pos 2 versi 2 "Jalan di Tempat". Semua waktu diikat ke kata lewat w(), jadi cukup ganti kata.json saat narasi Brave masuk.
Orang di atas Bumi -> lingkaran -> lilitan ditarik -> tidur 8 jam -> 1 tahun -> belakang/depan -> orang tadi, kini melaju.
Satuan 1 = jarak Bumi-Matahari. Matahari di titik asal; masa lalu tertinggal di kiri."""
from mesin import *
import infografis as g, efek
D_=os.path.dirname(os.path.abspath(__file__));KT=json.load(open(D_+'/kata.json'));NS=json.load(open(D_+'/naskah.json'));DUR=NS['durasi']
def w(ad,kata,ke=0,akhir=False):return [k for k in KT if k[0]==ad-1 and k[1].strip('.,?').lower()==kata.lower()][ke][3 if akhir else 2]
A=[q['mulai'] for q in NS['adegan']]+[DUR]
I_=radians(59.6);E1=np.array([cos(I_),0,-sin(I_)]);E2=np.array([0,1.,0]);ASLI=48.5     # 7,26 miliar km / 149,6 juta km
R_=np.random.default_rng(5);N=130000;U=np.sort(R_.random(N));JX=R_.normal(0,1,(N,3));V=R_.random((3,2600))
# --- waktu penting
Z1=(w(1,'galaksi',akhir=True)-.15,A[1]+.75)                       # Bumi besar mengecil jadi titik di orbit
SAMA=w(2,'sama');JLN=w(3,'berjalan');TRK=w(3,'terentang');LRS=w(3,'lurus')
Z2=(A[3]-.45,A[3]+.7);TH=w(4,'Dalam');Z3=(TH-.25,TH+.85)           # masuk ke orang tidur, lalu keluar ke 1 tahun
Z4=(A[4]-.45,A[4]+.45);BLK=w(5,'belakang');DPN=w(5,'depan');TTP=w(5,'dua-duanya')
Z5=(A[5]-.45,A[5]+.7);DPN6=w(6,'depan')
GA=(w(3,'mengelilingi')-.1,w(3,'mengelilingi')+.95);GB=(w(3,'Putaran')-.8,w(3,'Putaran')+.2)   # mundur sampai seluruh galaksi terlihat, lalu kembali
def gz(t):return ease(*GA,t)*(1-ease(*GB,t))
def maju(t):return 1.25*ease(JLN-.1,JLN+1.1,t) if t<TRK else exp(kunci([(0,0,log(1.25)),(TRK,LRS+.1,log(ASLI))],t))
_tx=np.linspace(0,DUR+1,4201);F_=np.interp(_tx,[0,Z1[0],A[1]+.5,SAMA,SAMA+.45,JLN,TRK,LRS,Z2[1],Z3[0],Z3[1],Z4[0],BLK,BLK+.75,DPN+.1,DPN+.9,Z5[0],DUR+1],[.62,.62,.66,1.62,1.66,2.1,4.6,5.75,6.02,6.12,6.3,6.4,6.5,6.56,7.0,7.03,7.10,7.3]);F_=np.convolve(np.pad(F_,20,'edge'),np.hanning(41)/np.hanning(41).sum(),'valid')
def putar(t):return float(np.interp(t,_tx,F_))                     # tahun; .5 = paling belakang, 1 = paling depan
def skala(t):return exp(-gz(t)*log(118/5))*exp(kunci([(0,0,log(250)),(JLN-.3,JLN+1.1,log(118)),(TRK,LRS+.1,log(17.2)),(*Z2,log(250)),(*Z3,log(17.2)),(*Z4,log(270)),(*Z5,log(250))],t))
def besar(t):return kunci([(0,0,1),(*Z1,0),(*Z2,1),(*Z3,0),(*Z5,1)],t)   # 1 = Bumi besar dengan orang
def rg(t):return 6+184*besar(t)**1.6
def bumi(f):return np.cos(f)[...,None]*E1+np.sin(f)[...,None]*E2
def kamera(t):
    S=skala(t);k=buat_kamera(kunci([(0,0,-62),(JLN-.3,JLN+1.1,-76),(TRK,LRS+.1,-90)],t),kunci([(0,0,20),(TRK,LRS+.1,8),(*Z4,16)],t),S,kunci([(0,0,510),(JLN-.3,JLN+1.1,800),(TRK,LRS+.1,905),(*Z4,500)],t),745)
    b=proyeksi(bumi(np.array(2*pi*putar(t))),k);m=besar(t);xt=kunci([(0,0,510),(*Z5,480),(DPN6,DUR,620)],t)
    z=gz(t);return (*k[:5],k[5]+(xt-b[0])*m+(510-k[5])*z,k[6]+(850-b[1])*m+(SG[1]-k[6])*z)
# --- langit: semua titik dipasang di koordinat layar (piksel)
def layar(k,X,Y,warna,I,uk=.85):
    n=len(X);o=np.empty((n,8));o[:,:3]=((X-k[5])/k[4])[:,None]*k[1]+((k[6]-Y)/k[4])[:,None]*k[2];o[:,3:6]=warna;o[:,6]=I;o[:,7]=uk;return o
_b=np.random.default_rng(21);NB=5200;BX,BY=_b.random(NB)*1080,_b.random(NB)*1920;BI=.05+.10*_b.random(NB)+.9*_b.random(NB)**22;BF=_b.random(NB)*7
BC=np.array([(.72,.83,1.),(1,1,1),(1,.86,.66)])[_b.choice(3,NB,p=[.45,.35,.2])]
_n=52000;_s=_b.random(_n)*2600-1300;_l=_b.normal(0,1,_n)*(120+50*np.sin(_s/210))+55*np.sin(_s/330);_a=radians(-58);PX,PY=600+_s*cos(_a)-_l*sin(_a),960+_s*sin(_a)+_l*cos(_a)
PI_=.085*(.4+.9*_b.random(_n))*(1-.8*np.exp(-((_l-18*np.sin(_s/95)-25*np.sin(_s/260))/26)**2));PC=np.where((_b.random(_n)<.55)[:,None],(.52,.62,1.),(1.,.72,.52))   # pita Bima Sakti dengan jalur debu gelap
def _galaksi_kecil():
    # (x, y, jari-jari, kemiringan 0=tipis..1=penuh, putaran, spiral?, terang)
    o=[];T=[(912,150,40,.26,.5,1,.8),(170,205,15,.6,1.9,0,.6),(88,575,11,.35,2.6,0,.5),(1000,455,13,.8,.3,0,.45),(965,1345,24,.18,2.2,0,.7),(130,1420,52,.42,2.75,1,.9),(585,1500,10,.7,1.,0,.5),(905,1690,64,.24,.62,1,1.),(330,1745,16,.5,.2,0,.55),(52,1040,8,.6,1.4,0,.5),(560,70,9,.4,2.,0,.5),(500,1850,12,.3,1.1,0,.5),(735,1590,7,.8,0,0,.45),(1040,960,7,.5,2.4,0,.45),(330,95,7,.7,.8,0,.4),(250,1590,8,.4,1.7,0,.45)]
    for X,Y,R,mr,p,sp,tr in T:
        n=int(170*R);q=-np.log(1-_b.random(n)*.985)/3.4;a=(pi*_b.integers(0,2,n)+2.3*np.log(q+.10)+_b.normal(0,.62,n)) if sp else 2*pi*_b.random(n);x_,y_=q*np.cos(a),q*np.sin(a)*mr+_b.normal(0,.035,n)
        h=np.exp(-q*5)[:,None];w_=np.array([1,.78,.52])*h+(np.array([.50,.66,1]) if sp else np.array([1,.86,.70]))*(1-h);o.append(np.column_stack([X+R*(x_*cos(p)-y_*sin(p)),Y+R*(x_*sin(p)+y_*cos(p)),w_,np.full(n,.016*tr*(R/20)**.55)]))
    return np.vstack(o)
GK=_galaksi_kecil()
# Bima Sakti utuh: Matahari di (0, 26 ribu tahun cahaya), bergerak ke kanan
SG=(510,585);_el=radians(43)
def galaksi_besar(t,k,z):
    Sg=9.4*exp((1-z)*log(45));T=efek.galaksi(1.2*(t-GA[0]),200000,1.25,sudut_palang=radians(-65));dx=T[:,0]*Sg;dy=((T[:,1]-26)*sin(_el)+T[:,2]*cos(_el))*Sg
    X,Y=k[5]+dx,k[6]-dy;ok=(X>0)&(X<1080)&(Y>0)&(Y<1920);return layar(k,X[ok],Y[ok],T[ok,3:6],T[ok,6]*jepit(z*1.6-.6),.85)
def jalur_matahari(k,z,a):                                             # titik layar pada orbit Matahari, a = sudut di belakang Matahari
    Sg=9.4*exp((1-z)*log(45));return k[5]-26*np.sin(a)*Sg,k[6]-(26*np.cos(a)-26)*sin(_el)*Sg
# --- Bumi bertitik, menggelinding di bawah kaki
_q=np.load(DI+'/peta.npz');_la,_lo,JN=np.radians(_q['la']),np.radians(_q['lo']-118),_q['jenis'];BP=np.stack([np.cos(_la)*np.cos(_lo),np.cos(_la)*np.sin(_lo),np.sin(_la)],1);BU=np.random.default_rng(3).random(len(BP))*1.;_h=np.histogram(np.sin(_la[JN<2]),40,(-1,1))[0];RP=np.clip(np.median(_h)/np.maximum(_h,1),.05,1.3)[np.clip(((np.sin(_la)+1)*20).astype(int),0,39)]   # ratakan kerapatan titik antarlintang
BW=np.array([(.04,.15,.30),(.30,.46,.24),(.34,.52,.26)])[np.minimum(JN,2)]
def gulir(t):return .55*t if t<Z2[0] else .55*Z2[0]+.10*(t-Z2[0]) if t<Z5[0] else .55*Z2[0]+.10*(Z5[0]-Z2[0])+.62*(t-Z5[0])
def bola(t,k):
    m=besar(t);R=rg(t)
    if R<9:return None
    s=satuan([.62,0,.78]);a=-gulir(t)-.25;c_,s_=cos(a),sin(a)     # sumbu putar condong ke penonton: permukaan di puncak bergerak ke kiri
    P=BP@np.array([[1,0,0],[0,1,0],[0,0,1.]]);X=P*c_+np.cross(s,P)*s_+np.outer(P@s,s)*(1-c_)
    ok=X[:,0]>.03;X=X[ok];d,r,u=k[:3];n=X[:,0];cah=np.clip(X@satuan([.55,-.45,.70]),0,1)
    p=bumi(np.array(2*pi*putar(t)))+(X[:,:1]*d+X[:,1:2]*r+X[:,2:3]*u)*R/k[4]
    return efek.tabel(*p.T,BW[ok].T,(.05+.55*cah)*np.clip(n*4,0,1)*(.65+.6*BU[ok])*np.where(JN[ok]==2,.075,1.)*RP[ok]*(R/190)**2*min(1,m*3)*.8,1.1)
def _jejak(n,t,umur,lebar,warna,terang,k,orbit=True):
    S=k[4];P=maju(t);f=2*pi*putar(t);a=U[:n]*umur if n==N else U[::N//n][:n]*umur;p=np.zeros((len(a),3));p[:,0]=-P*a
    if orbit:p+=bumi(f-2*pi*a)
    L=umur*hypot(P,2*pi*orbit)*S;p+=JX[:len(a)]*lebar/S;I=terang*min(L,9000)/len(a)*(1-a/umur*.75)
    j=a*hypot(P,2*pi*orbit)*S;I=I*(.85+1.9*np.exp(-(((j+620*t)%1000-500)/85)**2))
    if besar(t)>.02:q=p-bumi(np.array(f));I=I*(np.hypot(q@k[1],q@k[2])*S>rg(t)+2)
    return np.column_stack([p,np.tile(warna,(len(a),1)),I,np.full(len(a),.8)])
_ts=np.linspace(0,DUR+1,2200);_lj=np.array([min(560,maju(q)*skala(q)*1.2) for q in _ts]);_fs=np.concatenate([[0],np.cumsum((_lj[1:]+_lj[:-1])/2*np.diff(_ts))])
R_G=np.random.default_rng(9).normal(0,1.1,(2,5000))
def partikel(t):
    k=kamera(t);S=k[4];P=maju(t);d,r,u=k[:3];o=[];m=besar(t);diam=t<Z2[0]   # di pembuka, orbit belum terlihat
    gl=1-m if diam else 1
    umur=min(putar(t)+.9,kunci([(0,0,.93),(JLN,TRK,5),(TRK+.5,LRS+.1,1.3),(*Z2,.6),(*Z3,1.3),(*Z4,.8)],t))
    if gl>.01:o.append(_jejak(N,t,umur,1.5+1.5*m,EMAS,7*gl,k))
    if P>.05 and m<.98:o.append(_jejak(N//2,t,max(umur,.3),1.1,BIRU,3*jepit(P)*(1-m),k,False))
    laju=float(np.interp(t,_ts,_lj));fase=float(np.interp(t,_ts,_fs))
    X=(V[0]*1300-fase*(.35+.65*V[2]))%1300-110-k[5];Y=V[1]*1950-(1920-k[6])
    for q in np.linspace(0,1,7):o.append(np.column_stack([((X+q*laju*.05*(.35+.65*V[2]))/S)[:,None]*r+(Y/S)[:,None]*u,np.tile([.8,.88,1],(len(X),1)),.55*V[2]**5/7*(1+laju/200),np.full(len(X),.8)]))
    z=gz(t);nyala=.75+.25*np.sin(t*1.7+BF)
    X2=(BX-fase*.05)%1080;L=[layar(k,X2,BY,BC,BI*nyala*1.15,np.where(BI>.45,1.5,.85)),layar(k,GK[:,0],GK[:,1],GK[:,2:5],GK[:,5])]
    if z<.98:L.append(layar(k,PX,PY,PC,PI_*(1-z)))
    o+=L
    if z>.02:
        o.append(galaksi_besar(t,k,z));q=np.linspace(0,2.0*ease(GA[0]+.35,GB[0]+.3,t)+.01,5000);X3,Y3=jalur_matahari(k,z,q);o.append(layar(k,X3+R_G[0],Y3+R_G[1],EMAS,.55*z*(1-q/2.05)**1.3*(1+2.2*np.exp(-(((q*250+520*t)%420-210)/45)**2)),.9))
    if m>.02:                                                        # bintang tidak boleh tembus Bumi
        b=bumi(np.array(2*pi*putar(t)))
        for T in o[-7-len(L):]:q=T[:,:3]-b;T[:,6]*=np.hypot(q@r,q@u)*S>rg(t)
    q=bola(t,k)
    if q is not None:o.append(q)
    return np.vstack(o)
# --- orang
def ruas(x,P,tebal,warna,a):
    x.new_path();x.set_line_join(C.LINE_JOIN_ROUND);x.set_line_width(tebal);x.set_source_rgba(*warna,a);x.move_to(*P[0]);[x.line_to(*q) for q in P[1:]];x.stroke()
def orang(x,px,py,f,s,a,condong=.06):
    """Siluet berjalan ke kanan. py = tanah, f = fase langkah."""
    def kaki(q):
        th=.52*sin(q);lu=.95*max(0,sin(q+1.9))**1.4+.08;k_=(sin(th)*42,cos(th)*42);b=th-lu;e=(k_[0]+sin(b)*42,k_[1]+cos(b)*42);return k_,e,(e[0]+14*cos(b*.6),e[1]-14*sin(b*.6))
    KK=[kaki(f),kaki(f+pi)];h=max(q[1][1] for q in KK);pg=(px,py-(h+6)*s);T=lambda q:(pg[0]+q[0]*s,pg[1]+q[1]*s)
    bh=(condong*70,-66);jauh=(.62,.70,.80);dekat=(.97,.97,.95)
    def lengan(q):
        th=-.55*sin(q);sk=(bh[0]+sin(th)*30,bh[1]+8+cos(th)*30);b=th+.75;return [T((bh[0],bh[1]+8)),T(sk),T((sk[0]+sin(b)*28,sk[1]+cos(b)*28))]
    ruas(x,lengan(f+pi),11*s,jauh,a);ruas(x,[T((0,0))]+[T(q) for q in KK[1]],14*s,jauh,a)
    ruas(x,[T((0,0))]+[T(q) for q in KK[0]],14*s,dekat,a);ruas(x,[T((0,-4)),T(bh)],25*s,EMAS,a);ruas(x,lengan(f),11*s,dekat,a)
    titik(x,T((bh[0]+5,bh[1]-32)),17*s,dekat,a)
def tidur(x,px,py,s,a,t):
    T=lambda u,v:(px+u*s,py+v*s);kayu=(.62,.70,.80)
    ruas(x,[T(-92,10),T(-92,-52)],8*s,kayu,a);ruas(x,[T(92,10),T(92,-30)],8*s,kayu,a);ruas(x,[T(-92,-16),T(92,-16)],13*s,kayu,a)
    ruas(x,[T(-74,-31),T(-46,-31)],15*s,(.97,.97,.95),a);titik(x,T(-54,-50),17*s,(.97,.97,.95),a)
    n=2.5*sin(t*2.2);x.new_path();x.move_to(*T(-32,-24));x.curve_to(*T(-26,-66-n),*T(10,-62-n),*T(34,-52));x.curve_to(*T(58,-46),*T(84,-54),*T(86,-24));x.close_path();x.set_source_rgba(*EMAS,a);x.fill()
    for i in range(3):
        q=(t*.45+i/3)%1;teks(x,'Z',px+(-30+46*q+8*sin(q*6))*s,py-(76+82*q)*s,(22+16*q)*s,PUTIH,a*sin(pi*q),700,rata='c')
def status(x,t):
    J=[(0,'ILUSTRASI','UKURAN TIDAK BERSKALA'),(A[1],'SIMULASI','UKURAN BENDA TIDAK BERSKALA'),(A[3],'HITUNGAN','DARI KECEPATAN ±230 KM/DETIK'),(A[4],'SIMULASI','UKURAN BENDA TIDAK BERSKALA'),(A[5],'ILUSTRASI','UKURAN TIDAK BERSKALA')]
    J.insert(2,(GA[0]+.4,'ILUSTRASI','BENTUK BIMA SAKTI DISEDERHANAKAN'));J.insert(3,(GB[1]-.4,'SIMULASI','UKURAN BENDA TIDAK BERSKALA'))
    _,s,k=[q for q in J if q[0]<=t+1e-6][-1];wr={'ILUSTRASI':ABU,'SIMULASI':BIRU,'HITUNGAN':EMAS}[s]
    teks(x,f'{s}  •  {k}',510,1206,23,wr,.95,600,True,'c',1);teks(x,'DATA: NASA  •  DILIHAT DARI PUSAT GALAKSI' if t>=A[2] else 'DATA: NASA',510,1236,23,ABU,.95,600,True,'c',1)
def hamparan(x,t,k):
    S=k[4];m=proyeksi([0,0,0],k);f=2*pi*putar(t);b3=bumi(np.array(f));b=proyeksi(b3,k);B=besar(t);v=1-ease(0,.45,B)
    R=max(6,min(34,S*.12))
    v*=1-jepit(gz(t)*1.5-.3)
    if v>0:
        for rr,al in((R*3.2,.22),(R*1.7,.45)):
            q=C.RadialGradient(m[0],m[1],0,m[0],m[1],rr);q.add_color_stop_rgba(0,1,.8,.36,al*v);q.add_color_stop_rgba(1,1,.7,.2,0);x.set_source(q);x.new_path();x.arc(m[0],m[1],rr,0,7);x.fill()
        titik(x,m,R*.75,(1,.95,.78),v);rb=max(5,min(15,S*.055));titik(x,b,rb+3,(0,0,.02),.7*v);titik(x,b,rb,(.36,.68,1),v)
    # orang di atas Bumi
    puncak=b[1]-rg(t)
    if B>.05:
        s=B**1.6*1.02;al=ease(.15,.6,B)
        if t<Z2[0] or t>Z5[0]:orang(x,b[0],puncak+2,gulir(t)*11.2,s,al,.06 if t<Z2[0] else .2)
        else:tidur(x,b[0],puncak+2,s,al,t)
    # 1
    a=1-ease(Z1[0]-.1,Z1[0]+.25,t);label_besar(x,None,'JALAN DI TEMPAT?',PUTIH,a,72)
    # 2
    a=tampil(Z1[1]-.1,JLN-.3,t);teks(x,'MATAHARI',m[0],m[1]+R+44,27,PUTIH,a,rata='c',jarak=2)
    if v>.5:teks(x,'BUMI',b[0],b[1]-26,30,(.62,.84,1),v*(1-jepit(gz(t)*3)),700,rata='c')
    label_besar(x,'DILIHAT DARI MATAHARI','CUMA BERPUTAR',EMAS,tampil(Z1[1],w(2,'Setahun')-.45,t))
    label_besar(x,'SETAHUN SEKALI','KEMBALI KE TITIK INI',PUTIH,tampil(w(2,'Setahun')-.05,JLN-.35,t),60)
    a=tampil(Z1[1]-.2,JLN-.35,t)
    if a>0:
        p=proyeksi(bumi(np.array(2*pi*.62)),k);x.new_path();x.set_line_width(4);x.set_source_rgba(*PUTIH,a);x.arc(p[0],p[1],24,0,7);x.stroke();q=(t-SAMA)/.7
        if 0<q<1:x.new_path();x.set_line_width(5);x.set_source_rgba(*EMAS,1-q);x.arc(p[0],p[1],24+70*q,0,7);x.stroke()
    # 3
    a=tampil(JLN,GB[1]-.5,t);z=gz(t)
    if a>0:g.panah(x,(m[0]+30,m[1]),(1,0),110,EMAS,a*(1-z*.0),6)
    if z>.6:c_=jepit((z-.6)*3);penanda(x,m,(1,.95,.78),c_,t,8,38);teks(x,'KAMU DI SINI',m[0],m[1]-46,32,PUTIH,c_,700,rata='c',jarak=1)
    label_besar(x,'DILIHAT DARI GALAKSI','MATAHARI JUGA BERJALAN',EMAS,tampil(JLN,w(3,'Putaran')-.38,t),58)
    label_besar(x,'PUTARAN BUMI','TERENTANG',EMAS,tampil(w(3,'Putaran'),w(3,'hampir')-.4,t));label_besar(x,'SKALA ASLI','HAMPIR GARIS LURUS',EMAS,tampil(w(3,'hampir'),Z2[0]-.05,t))
    # 4
    a=tampil(Z2[1]-.35,Z3[0]-.1,t)
    if a>0:
        t1=w(4,'enam');q=ease(Z2[1]-.3,t1,t);jam=22*60+480*q
        teks(x,f'{int(jam//60)%24:02d}.{int(jam%60)//10*10:02d}',b[0]+190,b[1]-250,50,PUTIH,a,700,rata='c')
        label_besar(x,'SELAMA TIDUR 8 JAM','>6 JUTA KM' if t>=t1 else g.angka(round(6e6*ease(Z2[1]-.3,t1,t),-3))+' KM',EMAS,a,72)
    a=tampil(Z3[1]-.1,Z4[0]-.02,t)
    if a>0:
        l=proyeksi([-ASLI,0,0],k);y=m[1]+92;garis(x,(l[0],y),(m[0],y),PUTIH,.8*a,2.5)
        for q in(l[0],m[0]):garis(x,(q,y-12),(q,y+12),PUTIH,.8*a,2.5)
        teks(x,'1 TAHUN',(l[0]+m[0])/2,y+46,36,PUTIH,a,700,rata='c');label_besar(x,'DALAM SETAHUN','±7 MILIAR KM',EMAS,a,76)
    # 5
    a=ease(Z4[1]-.1,Z4[1]+.3,t)*(1-ease(Z5[0]-.1,Z5[0]+.25,t))
    if a>0:
        O=[proyeksi(q,k) for q in bumi(np.linspace(0,2*pi,121))]
        for p,q in list(zip(O,O[1:]))[::2]:garis(x,p,q,(.62,.84,1),.55*a,2.5)
        garis(x,(m[0],m[1]-300),(m[0],m[1]+300),PUTIH,.35*a,2,[8,10]);g.panah(x,(m[0]+R+20,m[1]),(1,0),250,EMAS,a,7);teks(x,'ARAH GERAK',m[0]+330,m[1]-26,26,EMAS,a,rata='c',jarak=1)
        h=float(b3[0]);u_=(.72,.82,.95) if h<0 else HIJAU;z=1-ease(TTP-.45,TTP-.15,t);penanda(x,b,u_,a,t,9,40)
        label_besar(x,'KADANG BUMI DI','BELAKANG' if h<0 else 'DEPAN',u_,a*z*jepit(abs(h)*14),72);label_besar(x,'DUA-DUANYA','TETAP MAJU',EMAS,a*muncul(TTP-.12,.35,t),72)
        if t>TTP-.12:g.panah(x,(b[0]+24,b[1]),(1,0),150*muncul(TTP-.12,.5,t),HIJAU,a,7)
    # 6
    label_besar(x,'TAHUN INI KAMU MAJU','±7 MILIAR KM',EMAS,tampil(Z5[1]-.2,w(6,'Tahun',1)-.4,t),76);label_besar(x,'TAHUN DEPAN','MAU SAMPAI DI MANA?',PUTIH,muncul(w(6,'Tahun',1),.35,t),62)
    status(x,t)
    if NS.get('sampel'):teks(x,'SAMPEL  •  SUARA BRAVE MENYUSUL',540,300,26,KORAL,.95,700,rata='c',jarak=2)
def sampul_gambar(x,t,k):                                             # orang di atas Bumi, sama dengan pembuka
    b=proyeksi(bumi(np.array(2*pi*putar(t))),k);orang(x,b[0],b[1]-rg(t)+2,pi*.5,1.12,1,.06)
