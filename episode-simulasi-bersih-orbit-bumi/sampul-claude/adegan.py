"""Gambar sampul orbit Bumi (bukan adegan video). python3 ../../panduan-render/kit/sampul.py .
Arah benar: dilihat dari sisi Matahari dengan utara di atas, Bumi melaju ke KIRI, jadi ekornya ke kanan."""
from mesin import *
import efek
def jejak(k):
    """Jejak kecepatan di bidang layar: lahir di tepi kanan Bumi, melengkung mengikuti orbit, memudar ke kanan."""
    d,r,u=k[0],k[1],k[2];g=np.random.default_rng(7);o=[]
    def tambah(X,Y,Z,w,I,z):
        n=len(X);p=X[:,None]*r+Y[:,None]*u+Z*d;o.append(np.column_stack([p,np.broadcast_to(w,(n,3)),I,np.full(n,z)]))
    for i in range(420):                                   # berkas dari badan Bumi
        y=g.uniform(-1,1);L=g.exponential(1.1)*(1.25-abs(y))+.25;n=int(500*L);s=g.random(n)**1.25*L;a=sqrt(1-y*y)
        w=np.array([1,.80,.42]) if g.random()<.4 else np.array([.45,.75,1]);X=a-.12+s;tambah(X,y*(1+.05*s)-.045*X**2,-.6,w,.55*(1-s/L)**1.4*g.uniform(.3,1),.8)
    for i in range(150):                                   # bintang yang tertarik jadi garis
        x0,y0=g.uniform(-2.2,3),g.uniform(-3.8,3.8);L=g.uniform(.1,.5);n=int(260*L);s=g.random(n);tambah(x0+s*L,y0-.09*x0*s*L,-1.2,np.array([.7,.82,1]),.16*g.random()*s,.7)
    X=np.linspace(-2.3,3.2,16000);X=X[(abs(X)>1.01)];tambah(X,-.045*X**2+g.normal(0,.006,len(X)),-.8,np.array([1,.8,.45]),np.full(len(X),.22),.7)   # orbit
    return np.vstack(o)
SIANG=117.
def kamera(t):
    c=efek.titik_bumi(-1.6,117.6,SIANG);return buat_kamera(degrees(atan2(c[1],c[0])),degrees(asin(c[2])),285,430,1100)
def partikel(t):
    k=kamera(t);return efek.gabung(jejak(k),efek.bola_bumi(k,SIANG,redup=.2))
def sampul_gambar(x,t,k):
    import sampul as s
    q=proyeksi(efek.titik_bumi(-6.2,106.82,SIANG),k);s.tanda(x,q,30);s.baris(x,'KAMU',q[1]+128,92,s.PUTIH,q[0]+10)
