"""Resep partikel. Tiap fungsi mengembalikan tabel n x 8 (x,y,z,r,g,b,terang,ukuran). Gabungkan dengan gabung(...)."""
from mesin import *
_c={}
def acak(nama,n,m):                     # acak tetap per nama, tidak berubah antarframe dan tidak saling terkait
    if(nama,n,m) not in _c:_c[nama,n,m]=np.random.default_rng(sum(map(ord,nama))*7919+n).random((m,n))
    return _c[nama,n,m]
def gabung(*T):return np.concatenate([q for q in T if q is not None and len(q)])
def halus(a,b,v):v=np.clip((v-a)/(b-a),0,1);return v*v*(3-2*v)
def tabel(x,y,z,warna,I,s):
    n=len(x);o=np.empty((n,8),'f4');o[:,0]=x;o[:,1]=y;o[:,2]=z
    for i in(0,1,2):o[:,3+i]=warna[i]
    o[:,6]=I;o[:,7]=s;return o
def bintang(k,n=900,terang=1.):         # latar diam di layar, jauh di belakang semua benda
    u=acak('bintang',n,3);d,r,up,g,S,cx,cy=k;L=2*2600/S;X=(u[0]*W-cx)*3/S;Y=(cy-u[1]*H)*3/S;p=g-d*L+X[:,None]*r+Y[:,None]*up
    return tabel(*p.T,(.85,.9,1),terang*(.12+.9*u[2]**6),.85)
def kamera_zoom(azimut,tinggi,S0,S1,z,fokus,pusat=(510,738),layar=(500,780)):
    """Zoom dari seluruh dunia (z=0, titik asal di `pusat`) ke satu benda (z=1, benda di `layar`).
    Benda bergerak LURUS di layar selama zoom, jadi tidak meleset di tengah jalan."""
    S=exp(log(S0)+z*log(S1/S0));b=1-S0/S*(1-z)
    return buat_kamera(azimut,tinggi,S,pusat[0]+(layar[0]-pusat[0])*z,pusat[1]+(layar[1]-pusat[1])*z,np.asarray(fokus,float)*b)
def angin_radial(t,rmaks,laju=.1,n=130000,terang=1.,panas=(1.,.68,.24),dingin=(.42,.56,.88)):
    """Aliran keluar ke segala arah (angin surya, ledakan). laju = bagian rmaks per detik, jadi rmaks boleh berubah saat zoom. Denyut radial; JANGAN beri pola sudut, nanti mirip galaksi."""
    u=acak('angin',n,4);z=2*u[0]-1;a=2*pi*u[1];q=np.sqrt(1-z*z);f=(u[2]+laju*t)%1;r=rmaks*f
    d=.16+1.15*(.5+.5*np.sin(f*22-laju*t*22+.9*np.sin(2*a+3*z)+.6*np.sin(7*z)))**3
    I=terang*d*(.3+.9*u[3])*np.clip(f*5,.10,1)*(1-halus(.62,1,f))*halus(.005,.04,f);g=halus(.05,.7,f)
    w=[panas[i]+(dingin[i]-panas[i])*g for i in range(3)]
    A=[tabel((r-e)*q*np.cos(a),(r-e)*q*np.sin(a),(r-e)*z,w,I*m,.88) for e,m in((0,1),(rmaks*.004,.7),(rmaks*.008,.45))];return np.concatenate(A)
def selubung(t,k,jari,n=300000,terang=1.,ekor=2.78,warna=((.16,.42,.98),(.34,.80,.98)),pudar=(150,420)):
    """Gelembung tipis tembus pandang dengan hidung ke +Z. jari(theta)=jari-jari pada sudut dari hidung.
    Tepinya terang karena permukaan dilihat menyamping; tengahnya hampir kosong."""
    u=acak('selubung',n,4);ph=2*pi*u[0];e=(u[1]+t*.006*(1+u[2]))%1;th=ekor*e**.72
    r=jari(th)*(1+.016*np.sin(5*ph+7*th-1.1*t)+.012*np.sin(9*ph-12*th+.8*t));dr=(jari(th+.002)-jari(th-.002))/.004
    s,c=np.sin(th),np.cos(th);nz=r*c+dr*s;ns=r*s-dr*c;m=np.hypot(nz,ns);nz/=m;ns/=m;d=k[0];x,y,z=r*s*np.cos(ph),r*s*np.sin(ph),r*c
    f=(1-np.abs(ns*np.cos(ph)*d[0]+ns*np.sin(ph)*d[1]+nz*d[2]))**2;serat=.35+.9*(.5+.5*np.sin(7*ph+2.2*np.sin(5*th-.35*t)+3*th))**3
    g=halus(-160,110,z);w=[warna[0][i]+(warna[1][i]-warna[0][i])*g for i in range(3)]
    return tabel(x,y,z,w,terang*(.05+.5*f)*serat*(.5+u[3])*(1-halus(*pudar,-z)),.85)
def sinar_masuk(t,jari,n=260,lolos=.30,terang=1.,warna=(1.,.42,.34),jauh=330):
    """Peluru dari segala arah menuju pusat. Sebagian besar berbelok di selubung, sebagian kecil lolos."""
    u=acak('sinar',n,9);T0=2.1+1.3*u[0];ph=t/T0+u[1];putar=np.floor(ph);f=ph-putar
    h=lambda i:(u[i]*997.13+putar*(.6180339+i*.0731))%1                 # arah baru tiap putaran
    z=2*h(2)-1;z=np.where(z<-.55,-z,z);a=2*pi*h(3);q=np.sqrt(1-z*z);D=np.stack([q*np.cos(a),q*np.sin(a),z],1);C0=np.stack([h(4)-.5,h(5)-.5,h(6)-.5],1)*110
    s=np.linspace(0,jauh,80);J=C0[:,None]+D[:,None]*(jauh-s)[None,:,None];R=np.linalg.norm(J,axis=2);masuk=R<jari(np.arccos(np.clip(J[:,:,2]/R,-1,1)));kena=np.where(masuk.any(1),s[masuk.argmax(1)],1e9)
    P=C0+D*(jauh-np.minimum(kena,jauh))[:,None];nn=P/np.linalg.norm(P,axis=1)[:,None];v=-D;pantul=v-1.75*np.sum(v*nn,1)[:,None]*nn;lulus=u[7]<lolos;o=[]
    for m in range(34):
        w=f*560-1.25*m;ok=(w>0)&(kena<1e8);dl=np.maximum(w-kena,0);bel=(~lulus)&(dl>0)
        p=np.where(bel[:,None],P+pantul*dl[:,None],C0+D*(jauh-w)[:,None]);I=terang*.85*(1-m/34)*halus(0,60,w)*np.where(bel,1-halus(10,75,dl),np.where(dl>0,.8*(1-halus(150,230,dl)),1))*ok
        o.append(tabel(*p.T,warna,I,1.6 if m==0 else 1.))
    return np.concatenate(o)
def galaksi(T,n=300000,terang=1.,putar=2*pi/230,sudut_palang=radians(-65)):
    """Galaksi berpalang. T juta tahun. Pusat sengaja redup supaya palang terbaca."""
    u=acak('galaksi',n,6);r=np.minimum(-10.5*np.log(1-u[0]*.992)+2*u[1],52);a=2*pi*u[2]-putar*26/np.sqrt(r*r+12)*T;z=.33*np.sqrt(-2*np.log(u[3]+1e-9))*np.cos(2*pi*u[4])*(1+3*np.exp(-r*.35))
    pola=-.85*putar*T;ps=a-pola-4.45*np.log((r+.5)/26)-.55;L=(.5+.5*np.cos(4*ps))**3.2*(.55+.75*(.5+.5*np.cos(2*ps)))*halus(8,15,r)
    debu=1-.55*(.5+.5*np.cos(4*ps+1.15))**6*halus(9,15,r);h=1-halus(5,24,r)
    I=terang*((.085+.95*L)*debu*(1-halus(36,52,r))*(.3+1.4*u[5]**3)*(1-.6*(1-halus(3,13,r)))*(.18+.82*halus(1.5,8,r))+.012*np.exp(-r*.16))
    A=tabel(r*np.cos(a),r*np.sin(a),z,(.62+.38*h,.76+.02*h,1-.48*h),I,.85)
    m=n//4;g=np.sqrt(-2*np.log(acak('palang1',m,3)+1e-9))*np.cos(2*pi*acak('palang2',m,3))
    bx,by,bz=(acak('palang1',m,3)[0]-.5)*20+g[0]*.7,g[1]*1.1,g[2]*.7;s=sudut_palang+pola;ok=np.abs(bx)<13
    return np.concatenate([A,tabel(bx*np.cos(s)-by*np.sin(s),bx*np.sin(s)+by*np.cos(s),bz,(1,.80,.50),.026*terang*ok*(1-.55*np.abs(bx)/11),.85)])
def bola_bumi(k,lon_siang=118,sorot=1.,redup=1.,miring=23.44):
    """Bumi dari titik peta (buat dulu: python3 peta.py). Matahari di arah +X, sumbu miring sesuai solstis Desember."""
    if 'peta' not in _c:q=np.load(DI+'/peta.npz');_c['peta']=[np.radians(q['la']),np.radians(q['lo']),q['jenis'],np.random.default_rng(3).random(len(q['la']))]
    la,lo,j,u=_c['peta'];s,c=sin(radians(miring)),cos(radians(miring));h=lo-radians(lon_siang);v=np.cos(la)*np.cos(h);x=-s*np.sin(la)+c*v;y=np.cos(la)*np.sin(h);z=c*np.sin(la)+s*v
    d=k[0];n=x*d[0]+y*d[1]+z*d[2];bt=1/(2600/k[4]);ok=n>bt;x,y,z,j,u,n=[q[ok] for q in(x,y,z,j,u,n)]
    siang=halus(-.09,.16,x);C=np.array([(.03,.105,.20),(.17,.18,.185),(.62,.59,.53)])[j];I=(siang*(.75+.45*x)+.12)*halus(bt,bt+.12,n)*(.65+.6*u)*redup*np.where(j==2,.085*sorot,1.)
    return tabel(x,y,z,C.T,I,1.15)
def titik_bumi(lat,lon,lon_siang=118,miring=23.44):
    a,h=radians(lat),radians(lon-lon_siang);s,c=sin(radians(miring)),cos(radians(miring));v=cos(a)*cos(h);return np.array([-s*sin(a)+c*v,cos(a)*sin(h),c*sin(a)+s*v])
