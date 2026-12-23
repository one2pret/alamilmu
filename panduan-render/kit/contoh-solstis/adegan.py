"""Peta Indonesia + batang perbandingan (gaya episode solstis). Jalankan dulu: python3 peta.py"""
from infografis import *
import efek
def siang(t):return 164-.8*t                                   # bujur tengah hari; Bumi berputar pelan ke timur
def kota(lat,lon,t,k):return proyeksi(efek.titik_bumi(lat,lon,siang(t)),k)
def kamera(t):
    c=efek.titik_bumi(-1.6,117.6,siang(t));q=ease(6.0,7.4,t)
    return buat_kamera(degrees(atan2(c[1],c[0])),degrees(asin(c[2])),730+4*t,520,800-125*q)
def partikel(t):k=kamera(t);return efek.gabung(efek.bintang(k),efek.bola_bumi(k,siang(t),redup=.85))
def hamparan(x,t,k):
    sebut(x,t,kota(-6.2,106.82,t,k),(420,1010),'JAKARTA','SIANG TERPANJANG',EMAS,.5,5.95,54,t_besar=1.75)
    sebut(x,t,kota(3.59,98.67,t,k),(300,560),'MEDAN','SIANG TERPENDEK',BIRU,4.05,5.95,54,t_besar=5.2)
    sebut(x,t,kota(5.89,95.32,t,k),(265,500),'SABANG',None,BIRU,6.5,13.6)
    sebut(x,t,kota(-10.73,123.05,t,k),(740,850),'ROTE',None,EMAS,10.55,13.6)
    batang_banding(x,t,[('SABANG',11+47/60,'±11 J 47 M',BIRU,6.6,7.5,9.6),('ROTE',12.75,'±12 J 45 M',EMAS,10.6,11.0,12.4)],
        kotak=(100,922,860),selisih=('SELISIH ±58 MENIT',12.3),nol='0 JAM')
    label_sumber(x,'SIMULASI TIDAK BERSKALA  •  WAKTU SOLSTIS: BMKG','LAMA SIANG: HITUNGAN ASTRONOMIS')
def sampul_gambar(x,t,k):      # dua kota yang disebut di sampul harus terlihat di peta (lihat ../../SAMPUL.md)
    import sampul as s
    for n,la,lo,dx,dy in(('JAKARTA',-6.2,106.82,40,138),('MEDAN',3.59,98.67,20,-56)):
        q=kota(la,lo,t,k);s.tanda(x,q,34);s.baris(x,n,q[1]+dy,90,s.PUTIH,q[0]+dx)
