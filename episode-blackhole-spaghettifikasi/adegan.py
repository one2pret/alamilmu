"""Sampul black hole spaghettifikasi — rancangan Muse.
Gambar utama: cakram akresi partikel miring mengelilingi bayangan hitam,
cincin foton terang, dan siluet astronot yang meregang menuju lubang
(sampul_gambar). Bukan salinan contoh-solstis/contoh-heliosfer."""
from mesin import *
import sampul as S
r_=np.random.default_rng(23)
# cakram akresi: rapat di dalam, menipis keluar
N=260000
R=3.2+26*r_.random(N)**2.4
A=r_.random(N)*2*pi
Z=r_.normal(0,.16,N)*(R/8)
B=.35+1.5*r_.random(N)**3
# aliran jatuh: spiral masuk dari kanan atas menuju cakram
M=26000;u=r_.random(M)
def kamera(t):
    return buat_kamera(-90,30,15.5,cx=470,cy=950)
def partikel(t):
    a=A-2.6*t/np.sqrt(R)          # putaran diferensial: dalam lebih cepat
    panas=np.clip(1-(R-3.2)/16,0,1)
    I=B*(.16+1.15*np.exp(-(R-3.4)/4.5))*(1-np.clip((R-24)/7,0,1))
    disk=np.stack([R*np.cos(a),R*np.sin(a),Z,
                   .85+.15*panas,.55+.32*panas,.30+.25*(1-panas),I,np.full(N,.9)],1)
    # cincin foton: lingkaran partikel sangat terang di tepi bayangan
    K=9000;th=np.linspace(0,2*pi,K)+r_.normal(0,.004,K)
    ring=np.stack([3.05*np.cos(th),3.05*np.sin(th),r_.normal(0,.05,K),
                   np.ones(K),.93*np.ones(K),.78*np.ones(K),np.full(K,2.6),np.full(K,1.1)],1)
    # aliran gas jatuh melengkung dari kanan atas
    s=u;ang=2.4-2.0*s;rad=26-20*s**1.4
    alir=np.stack([rad*np.cos(ang),rad*np.sin(ang),2.5*(1-s)+r_.normal(0,.3,M),
                   np.full(M,.95),np.full(M,.72),np.full(M,.45),.22*(1-s)+.06,np.full(M,.8)],1)
    # bintang latar
    J=5000
    bintang=np.stack([r_.normal(0,60,J),r_.normal(0,60,J),r_.normal(0,25,J),
                      np.full(J,.8),np.full(J,.85),np.ones(J),.28*r_.random(J),np.full(J,.7)],1)
    return np.vstack([bintang,alir,disk,ring])
def _astronot(x):
    """Siluet astronot meregang menuju lubang di kiri bawah: helm bulat
    terpisah di kanan atas, tubuh memanjang menipis, dua kaki tertinggal."""
    x.new_path()
    x.move_to(745,735)
    x.curve_to(650,830,540,935,455,1005)
    x.curve_to(545,962,680,885,790,828)
    x.close_path();x.fill()
    x.new_path();x.arc(795,738,56,0,7);x.fill()          # helm
    x.set_line_width(30);x.move_to(745,812);x.curve_to(640,885,545,950,478,998);x.stroke()  # lengan tertarik
    x.set_line_width(32);x.move_to(790,820);x.curve_to(855,875,900,915,935,968);x.stroke()  # kaki 1
    x.set_line_width(28);x.move_to(762,838);x.curve_to(812,905,845,950,862,1005);x.stroke() # kaki 2
def sampul_gambar(x,t,k):
    # bayangan lubang hitam: cakram hitam di pusat, cincin foton partikel mengelilinginya
    c=proyeksi([0,0,0],k)
    x.new_path();x.arc(c[0],c[1],15.5*2.9,0,7);x.set_source_rgb(0,0,.01);x.fill()
    S.siluet(x,_astronot)
