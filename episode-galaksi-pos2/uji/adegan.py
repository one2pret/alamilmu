"""Uji visual Pos 2: lingkaran -> pegas rapat (keliru) -> ditarik ke skala asli -> depan/belakang. Satuan: 1 = jarak Bumi-Matahari.
Matahari selalu di titik asal; masa lalu tertinggal di kiri. Bidang orbit membentuk sudut 59,6 derajat terhadap arah gerak."""
from mesin import *
import infografis as g
I_=radians(59.6);E1=np.array([cos(I_),0,-sin(I_)]);E2=np.array([0,1.,0]);ASLI=48.5     # 7,26 miliar km / 149,6 juta km
R_=np.random.default_rng(5);N=130000;U=np.sort(R_.random(N));JX=R_.normal(0,1,(N,3));V=R_.random((3,2600))
# kunci: (mulai bergerak, selesai, nilai tujuan)
def maju(t):return 1.25*ease(3.9,5.2,t) if t<7.7 else exp(kunci([(0,0,log(1.25)),(7.7,9.9,log(ASLI))],t))   # berapa jauh Matahari maju per tahun
F_=np.interp(np.linspace(0,17,1701),[0,3.8,4.4,7.7,9.9,12,12.4,16,17],[.02,1.3,1.6,5.0,6.1,6.35,6.38,7.0,7.06]);F_=np.convolve(np.pad(F_,30,'edge'),np.hanning(61)/np.hanning(61).sum(),'valid')
def putar(t):return float(np.interp(t,np.linspace(0,17,1701),F_))                                          # tahun yang sudah lewat; .5 = paling belakang, 1 = paling depan
def skala(t):return exp(kunci([(0,0,log(250)),(3.7,5.2,log(118)),(7.7,9.9,log(17.2)),(11.6,12.5,log(270))],t))
def bumi(f):return np.cos(f)[...,None]*E1+np.sin(f)[...,None]*E2
def kamera(t):
    return buat_kamera(kunci([(0,0,-62),(3.7,5.2,-76),(7.7,9.9,-90)],t)+1.5*sin(t*.3)*(1-ease(7.7,9.9,t)),kunci([(0,0,20),(7.7,9.9,8),(11.6,12.5,16)],t),skala(t),kunci([(0,0,510),(3.7,5.2,800),(7.7,9.9,905),(11.6,12.5,500)],t),745)
def _jejak(n,t,umur,lebar,warna,terang,orbit=True):
    S=skala(t);P=maju(t);f=2*pi*putar(t);a=U[:n]*umur if n==N else U[::N//n][:n]*umur;p=np.zeros((len(a),3));p[:,0]=-P*a
    if orbit:p+=bumi(f-2*pi*a)
    L=umur*hypot(P,2*pi*orbit)*S;p+=JX[:len(a)]*lebar/S;I=terang*min(L,9000)/len(a)*(1-a/umur*.75)
    return np.column_stack([p,np.tile(warna,(len(a),1)),I,np.full(len(a),.8)])
def partikel(t):
    S=skala(t);P=maju(t);d,r,u=kamera(t)[:3];o=[]
    umur=min(putar(t)+.9,kunci([(0,0,.93),(3.9,6,5),(8.2,9.9,1.3),(11.6,12.5,.8)],t))
    o.append(_jejak(N,t,umur,1.5,EMAS,7))
    if P>.05:o.append(_jejak(N//2,t,max(umur,.3),1.1,BIRU,3*jepit(P),False))
    laju=min(520,P*S*1.2)                                              # bintang latar bergeser ke kiri: tanda Matahari maju
    fase=np.trapezoid([min(520,maju(q)*skala(q)*1.2) for q in np.linspace(0,t,60)],np.linspace(0,t,60)) if t>0 else 0
    X=(V[0]*1300-fase*(.35+.65*V[2]))%1300-650+540-kamera(t)[5];Y=V[1]*1950-975;k=7;T=np.linspace(0,1,k)
    for q in T:o.append(np.column_stack([((X+q*laju*.05*(.35+.65*V[2]))/S)[:,None]*r+(Y/S)[:,None]*u-d*3*0,np.tile([.8,.88,1],(len(X),1)),.55*V[2]**5/k*(1+laju/200),np.full(len(X),.8)]))
    return np.vstack(o)
def hamparan(x,t,k):
    S=k[4];m=proyeksi([0,0,0],k);f=2*pi*putar(t);b3=bumi(np.array(f));b=proyeksi(b3,k)
    R=max(6,min(34,S*.12));C_=C
    for rr,al in((R*3.2,.22),(R*1.7,.45)):
        q=C_.RadialGradient(m[0],m[1],0,m[0],m[1],rr);q.add_color_stop_rgba(0,1,.8,.36,al);q.add_color_stop_rgba(1,1,.7,.2,0);x.set_source(q);x.new_path();x.arc(m[0],m[1],rr,0,7);x.fill()
    titik(x,m,R*.75,(1,.95,.78));titik(x,b,max(5,min(15,S*.055))+3,(0,0,.02),.7);titik(x,b,max(5,min(15,S*.055)),(.36,.68,1))
    a=1-ease(3.3,3.8,t);teks(x,'MATAHARI',m[0],m[1]+R+44,27,PUTIH,a,rata='c',jarak=2);teks(x,'BUMI',b[0],b[1]-26,30,(.62,.84,1),a,700,rata='c')
    label_besar(x,'DILIHAT DARI MATAHARI','LINGKARAN',EMAS,tampil(.9,3.3,t))
    a=tampil(5.0,7.7,t);label_besar(x,'YANG SERING DIGAMBAR','PEGAS RAPAT: KELIRU',KORAL,a,58)
    a=tampil(4.1,7.4,t)
    if a>0:g.panah(x,(m[0]+30,m[1]),(1,0),110,EMAS,a,6)
    a=tampil(9.9,11.55,t)
    if a>0:
        l=proyeksi([-ASLI,0,0],k);y=m[1]+92;garis(x,(l[0],y),(m[0],y),PUTIH,.8*a,2.5)
        for q in(l[0],m[0]):garis(x,(q,y-12),(q,y+12),PUTIH,.8*a,2.5)
        teks(x,'1 TAHUN = ±7,26 MILIAR KM',(l[0]+m[0])/2,y+44,34,PUTIH,a,700,rata='c')
        teks(x,'LEBAR ±300 JUTA KM',(l[0]+m[0])/2,m[1]-56,30,(.62,.84,1),a,rata='c')
        label_besar(x,'SKALA ASLI','HAMPIR GARIS LURUS',EMAS,a)
    a=ease(12.1,12.6,t)
    if a>0:
        O=[proyeksi(q,k) for q in bumi(np.linspace(0,2*pi,121))]
        for p,q in list(zip(O,O[1:]))[::2]:garis(x,p,q,(.62,.84,1),.55*a,2.5)
        garis(x,(m[0],m[1]-330),(m[0],m[1]+300),PUTIH,.35*a,2,[8,10]);g.panah(x,(m[0]+R+20,m[1]),(1,0),250,EMAS,a,7);teks(x,'ARAH GERAK',m[0]+330,m[1]-26,26,EMAS,a,rata='c',jarak=1)
        h=float(b3[0]);dp=ease(-.06,.06,h);w=[KORAL[i]+(HIJAU[i]-KORAL[i])*dp for i in range(3)];w=(.72,.82,.95) if h<0 else HIJAU
        penanda(x,b,w,a,t,9,40);label_besar(x,'BUMI SEKARANG DI','BELAKANG' if h<0 else 'DEPAN',w,a*jepit(abs(h)*14),72)
    label_sumber(x,'SIMULASI  •  UKURAN BENDA TIDAK BERSKALA','LINTASAN DIHITUNG DARI DATA NASA')
