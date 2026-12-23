"""Gelembung tembus pandang + angin surya + penggaris 3D + sinar kosmik (gaya episode heliosfer).
Satuan: jarak Bumi-Matahari (SA). Hidung gelembung ke +Z."""
from infografis import *
import efek
jari=lambda th:115*(2/(1.0004+np.cos(th)))**.46
V1=np.array([sin(radians(35)),0,cos(radians(35))]);V2=np.array([-sin(radians(32)),cos(radians(32))*sin(radians(34)),cos(radians(32))*cos(radians(34))])
def dekat(t):return ease(5.5,7.9,t)*(1-ease(12.7,15.1,t))
def kamera(t):
    z=dekat(t);S=exp(log(2.25)+z*log(15.5/2.25))*(1+.003*t);return buat_kamera(-112-22*z-10*ease(20,22,t)+.35*t,-2+4*z,S,512-10*z,860-65*z)
def partikel(t):
    k=kamera(t);z=dekat(t);kos=ease(21.6,22.9,t)
    return efek.gabung(efek.bintang(k),efek.selubung(t,k,jari,terang=.95-.75*z),
        efek.angin_radial(t,86-34*z,.11,n=90000,terang=.085+.62*z**2),efek.sinar_masuk(t,jari,terang=kos) if kos>0 else None)
PL=[('BUMI',1,2.2,(.45,.75,1),5),('JUPITER',5.2,.2,(.93,.78,.6),7),('SATURNUS',9.55,3.6,(.95,.86,.62),6.5),('URANUS',19.2,5.3,(.6,.9,.93),6),('NEPTUNUS',30.07,.95,(.42,.56,1),6.5)]
def orbit(r,a):return [0,r*sin(a),r*cos(a)]
def hamparan(x,t,k):
    z=dekat(t);m=proyeksi([0,0,0],k)
    for n,r,ph,w,s in PL:
        if r*k[4]<14:continue
        P=[proyeksi(orbit(r,i*pi/60),k) for i in range(121)]
        for p,q in zip(P,P[1:]):garis(x,p,q,(.7,.8,.95),.3+.25*z,1.6)
        q=proyeksi(orbit(r,ph+.05*t),k);titik(x,q,s*(.55+.75*z),w)
        g=ease(7.2,8.2,t)*(1-ease(12.6,13.2,t))
        if g>0:x.select_font_face('barlow700');teks_pelat(x,n,q[0]+24,q[1]+8,21,PUTIH,g,'l')     # pelat: Jupiter dan Saturnus ada di area terang
    titik(x,m,3.2+k[4]*.42,(1,.95,.8))
    g=1-ease(5.3,5.9,t)
    for v,r,n,s in((V1,172,'VOYAGER 1','l'),(V2,149,'VOYAGER 2','r')):
        q=proyeksi(v*r,k);penanda(x,q,PUTIH,g*muncul(.25,.35,t),t,7,44);teks(x,n,q[0]+(18 if s=='l' else -18),q[1]-14,28,PUTIH,g*muncul(.25,.35,t),600,rata=s,jarak=2)
    sebut(x,t,m,(590,1000),'','KAMU DI SINI',EMAS,4.15,5.4)
    label_besar(x,'ANGIN SURYA' if t>11.7 else None,hitung(t,8.8,9.9,400)+' KM/DETIK',EMAS,tampil(8.7,12.5,t))
    penggaris(x,t,[0,0,0],V1*122,k,4,15.0,16.5,tampil(15.0,19.9,t))
    teks(x,'1× = JARAK NEPTUNUS',190,1000,26,(.62,.74,1),tampil(16.3,19.9,t),600,True,jarak=1)
    label_besar(x,'TEPI ±4× JARAK NEPTUNUS','HELIOSFER',BIRU,tampil(18.9,19.9,t),80)
    teks(x,'BUKAN DINDING PADAT',510,1130,44,BIRU,tampil(20.5,22.0,t),700,rata='c',jarak=2)
    label_besar(x,'SINAR KOSMIK','SEBAGIAN BESAR TERTAHAN',KORAL,tampil(24.35,27.6,t),58)
    label_sumber(x,'SIMULASI  •  TIDAK BERSKALA  •  SUMBER: NASA, NOAA','BENTUK: ILUSTRASI, MASIH DITELITI')
def sampul_gambar(x,t,k):      # tanda "kamu" di Bumi untuk sampul (lihat ../../SAMPUL.md)
    import sampul as s
    m=proyeksi([0,0,0],k);s.tanda(x,m,34);s.panah(x,(845,640),(960,720),(900,m[1]-130),(m[0]+52,m[1]-34))
