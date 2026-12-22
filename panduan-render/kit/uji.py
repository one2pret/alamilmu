"""Uji cepat fungsi yang mudah salah. python3 uji.py -> semua harus OK"""
from infografis import *
import efek
P=lambda t:[26*cos(-.6-.5*t),26*sin(-.6-.5*t),0]           # benda berputar searah jarum jam dilihat dari atas
F=P(0);L=[proyeksi(F,efek.kamera_zoom(-90,57,12,400,z,F)) for z in np.linspace(0,1,21)]
a,b=np.array(L[0][:2]),np.array(L[-1][:2]);u=(b-a)/np.linalg.norm(b-a);m=max(abs((q[0]-a[0])*u[1]-(q[1]-a[1])*u[0]) for q in L)
print('OK  ' if m<4 else 'GAGAL','zoom: benda menyimpang paling jauh',round(float(m),2),'px dari garis lurus')
print('OK  ' if abs(L[-1][0]-500)<1 and abs(L[-1][1]-780)<1 else 'GAGAL','zoom: benda berakhir di',[round(v) for v in L[-1][:2]])
k=buat_kamera(-90,57,12);d=arah_gerak(P,0,k);print('OK  ' if d[0]<0 and d[1]>0 else 'GAGAL','arah gerak: di kanan bawah, searah jarum jam = ke kiri bawah',[round(float(v),2) for v in d])
print('OK  ' if hitung(5,0,2,828000)=='±828.000' and hitung(0,0,2,100)=='0' and angka(25.9,1)=='25,9' else 'GAGAL','angka Indonesia')
k=buat_kamera(-112,0,2.3);j=lambda th:115*(2/(1.0004+np.cos(th)))**.46;n=0;T=efek.sinar_masuk(3.,j);print('OK  ' if np.isfinite(T).all() else 'GAGAL','partikel tanpa angka rusak')
