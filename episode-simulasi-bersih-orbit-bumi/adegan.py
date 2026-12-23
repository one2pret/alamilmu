"""Sampul orbit Bumi 107.000 km/jam — rancangan Muse.
Gambar utama: cincin orbit partikel mengelilingi Matahari terang di tengah,
Bumi biru terang di lintasan dengan jejak gerak memudar di belakangnya,
tanda + panah KAMU DI SINI (sampul_gambar). Bukan salinan contoh lain."""
from mesin import *
import sampul as S
r_=np.random.default_rng(107)
R=30.0; A_BUMI=2.25            # sudut Bumi di lintasan (rad)
def kamera(t):
    return buat_kamera(-90,24,15.0,cx=540,cy=1060)
def _bumi_pos():
    return np.array([R*cos(A_BUMI),R*sin(A_BUMI),0.0])
def partikel(t):
    bagian=[]
    # cincin orbit: partikel halus sepanjang lintasan penuh
    N=90000;a=r_.random(N)*2*pi;rr=R+r_.normal(0,.35,N)
    bagian.append(np.stack([rr*np.cos(a),rr*np.sin(a),r_.normal(0,.18,N),
        .55*np.ones(N),.68*np.ones(N),.95*np.ones(N),.14+.28*r_.random(N)**2,np.full(N,.8)],1))
    # jejak gerak: busur terang memudar di belakang Bumi (arah gerak melawan jarum jam dari atas)
    M=70000;s=r_.random(M)**1.6;aa=A_BUMI-1.15*s;rr=R+r_.normal(0,.55,M)*(0.4+s)
    bagian.append(np.stack([rr*np.cos(aa),rr*np.sin(aa),r_.normal(0,.3,M),
        .45+.4*(1-s),.75+.2*(1-s),np.ones(M),(1-s)**1.5*1.9+.08,np.full(M,1.0)],1))
    # Matahari: bola partikel hangat di pusat + halo
    K=60000;v=r_.normal(0,1,(K,3));v/=np.linalg.norm(v,axis=1,keepdims=True)
    rad=2.6*r_.random(K)**.4
    bagian.append(np.stack([v[:,0]*rad,v[:,1]*rad,v[:,2]*rad,
        np.ones(K),.72+.2*r_.random(K),.30+.25*r_.random(K),1.3+.9*r_.random(K),np.full(K,1.2)],1))
    H=40000;v=r_.normal(0,1,(H,3));v/=np.linalg.norm(v,axis=1,keepdims=True)
    rad=2.8+7.5*r_.random(H)**2.2
    bagian.append(np.stack([v[:,0]*rad,v[:,1]*rad,v[:,2]*rad,
        np.ones(H),.62*np.ones(H),.25*np.ones(H),.55*(1-(rad-2.8)/7.5)**2+.03,np.full(H,1.5)],1))
    # Bumi: kulit bola biru dengan bercak hijau-putih
    P=_bumi_pos();E=45000;v=r_.normal(0,1,(E,3));v/=np.linalg.norm(v,axis=1,keepdims=True)
    darat=(np.sin(3.1*v[:,0]+1.7)*np.sin(2.6*v[:,1]-.6)+np.sin(2.2*v[:,2]+2.9))>.55
    awan=r_.random(E)>.86
    cr=np.where(awan,.95,np.where(darat,.30,.16));cg=np.where(awan,.97,np.where(darat,.72,.45));cb=np.where(awan,1.,np.where(darat,.38,.95))
    bagian.append(np.stack([P[0]+2.35*v[:,0],P[1]+2.35*v[:,1],P[2]+2.35*v[:,2],
        cr,cg,cb,1.15+.5*r_.random(E),np.full(E,1.15)],1))
    # bintang latar
    B=9000;bx=r_.uniform(-70,70,B);by=r_.uniform(-70,70,B)
    bagian.append(np.stack([bx,by,r_.uniform(-38,-20,B),
        np.ones(B),np.ones(B),np.ones(B),.25+.75*r_.random(B)**3,np.full(B,.9)],1))
    return np.concatenate(bagian)
def sampul_gambar(x,t,k):
    p=proyeksi(_bumi_pos(),k)
    S.tanda(x,(p[0],p[1]),r=60)
    # cakram Bumi biru di dalam tanda supaya tidak pudar oleh cahaya tanda
    g=S.C.RadialGradient(p[0]-14,p[1]-16,4,p[0],p[1],46)
    g.add_color_stop_rgb(0,.55,.82,1);g.add_color_stop_rgb(.65,.14,.42,.92);g.add_color_stop_rgb(1,.05,.18,.55)
    x.set_source(g);x.new_path();x.arc(p[0],p[1],44,0,7);x.fill()
    x.set_source_rgb(.30,.72,.38)
    for dx,dy,rr in((-16,-8,15),(10,12,12),(16,-18,9),(-4,22,8)):
        x.new_path();x.arc(p[0]+dx,p[1]+dy,rr,0,7);x.fill()
    x.set_source_rgba(1,1,1,.85);x.new_path();x.arc(p[0]-6,p[1]-34,11,0,7);x.fill()
    # label di kanan Bumi, di ruang gelap dalam cincin; panah menunjuk balik ke Bumi
    lx,ly=p[0]+300,p[1]+6
    S.panah(x,(lx-168,ly-16),(lx-120,ly-34),(p[0]+105,p[1]-30),(p[0]+66,p[1]-18))
    x.select_font_face('Anton');x.set_font_size(56)
    s='KAMU DI SINI';e=x.text_extents(s);X=lx-e[2]/2;Y=ly
    x.set_line_join(1);x.new_path();x.move_to(X,Y);x.text_path(s)
    x.set_source_rgba(0,0,0,.92);x.set_line_width(10);x.stroke()
    x.move_to(X,Y);x.set_source_rgb(1,.80,.22);x.show_text(s)
