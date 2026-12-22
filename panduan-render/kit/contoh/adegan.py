"""Contoh kecil: cakram galaksi. Salin folder ini, lalu ganti tiga fungsi: kamera, partikel, hamparan."""
from mesin import *
r_=np.random.default_rng(1);N=260000
R=np.minimum(-10.5*np.log(1-r_.random(N)*.992)+2*r_.random(N),52);A0=r_.random(N)*2*pi;Z=r_.normal(0,.35,N)*(1+3*np.exp(-R*.35));B=.3+1.4*r_.random(N)**3
W0=2*pi/230   # radian per juta tahun; Matahari di 26 ribu tahun cahaya
F0=radians(-38)
def waktu(t):return -230*ease(.45,2.85,t)+230*ease(4.75,8.5,t)          # juta tahun
def matahari(t):a=F0-W0*waktu(t);return [26*cos(a),26*sin(a),0]
def kamera(t):return buat_kamera(-90+5*sin(t*.09),57+3*sin(t*.12),11.9*(1+.002*t),cx=510,cy=738)
def partikel(t):
    T=waktu(t);a=A0-W0*26/np.sqrt(R*R+12)*T                              # bagian dalam lebih cepat, bukan piringan kaku
    ps=a+.85*W0*T-4.45*np.log((R+.5)/26)-.55                             # ujung lengan TERTINGGAL di belakang putaran
    lengan=(.5+.5*np.cos(4*ps))**3.2*(.55+.75*(.5+.5*np.cos(2*ps)))*np.clip((R-8)/7,0,1)
    hangat=1-np.clip((R-5)/19,0,1);I=(.085+.95*lengan)*B*(1-np.clip((R-36)/16,0,1))*.85*(1-.5*np.clip((13-R)/10,0,1))+.035*np.exp(-R*.16)
    return np.stack([R*np.cos(a),R*np.sin(a),Z,.62+.38*hangat,.76+.02*hangat,1-.48*hangat,I,np.full(N,.85)],1)
def hamparan(x,t,k):
    P=[proyeksi([26*cos(i*pi/90),26*sin(i*pi/90),0],k) for i in range(181)]
    for p,q in zip(P,P[1:]):garis(x,p,q,(.72,.82,.95),.5,1.8)
    q=proyeksi(matahari(t),k);titik(x,q,18,EMAS,.25);titik(x,q,7,(1,.95,.78))
    teks(x,'KAMU DI SINI',q[0],q[1]+56,38,EMAS,1-ease(.55,.95,t),700,rata='c')
    g=tampil(2.8,4.45,t);penanda(x,q,HIJAU,g,t);teks(x,'DINOSAURUS BARU MUNCUL',min(q[0],760),q[1]+56,34,HIJAU,g,700,rata='c')
    T=abs(round(waktu(t)))
    if .5<t<9:label_besar(x,'JUTA TAHUN LALU' if T else None,(f'±{T}' if T==230 else str(T)) if T else 'SEKARANG',EMAS,1-ease(8.6,9,t))
    label_besar(x,'MENGELILINGI PUSAT GALAKSI','±828.000 KM/JAM',EMAS,tampil(10.0,12.3,t))
    label_sumber(x,'SIMULASI  •  TIDAK BERSKALA  •  SUMBER: NASA, NHM')
