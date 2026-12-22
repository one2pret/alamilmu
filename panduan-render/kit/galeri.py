"""Lembar contoh semua infografis pada tiga saat: awal, tengah, akhir -> galeri.jpg"""
from infografis import *
import infografis as I,cv2,mesin
NN=[('batang_banding',lambda x,t:batang_banding(x,t,[('SABANG',11.78,'±11 J 47 M',BIRU,0,.2,1.4),('ROTE',12.75,'±12 J 45 M',EMAS,.6,1.0,2.2)],(100,60,860),('SELISIH ±58 MENIT',2.2),'0 JAM')),
('batang_maju',lambda x,t:batang_maju(x,ease(.2,2.4,t),180,1,EMAS,'PERJALANAN VOYAGER 1',str(int(1977.7+34.95*ease(.2,2.4,t))),[(0,'1977'),(.34,'1989: NEPTUNUS'),(1,'2012')])),
('cincin_maju',lambda x,t:cincin_maju(x,.75*ease(.2,2.2,t),(510,180),120,hitung(t,.2,2.2,75)+'%','CONTOH')),
('garis_waktu',lambda x,t:garis_waktu(x,t,180,(-250,0),[(-230,'DINOSAURUS\n±230 juta tahun lalu',HIJAU,.6),(-66,'PUNAH\n±66 juta tahun lalu',KORAL,1.5),(0,'KINI',EMAS,2.1)],kini=-250+250*ease(.2,2.4,t))),
('rasio_titik',lambda x,t:rasio_titik(x,t,30,40,(210,80,600),.2,1.8)),
('grafik_garis',lambda x,t:grafik_garis(x,list(range(13)),[12+.6*sin((i-3)/12*2*pi) for i in range(13)],ease(.2,2.4,t),(200,50,680,220),ymin=11,ymaks=13,teks_x=[(0,'JAN'),(6,'JUL'),(12,'JAN')],teks_y=[(11,'11 J'),(12,'12 J'),(13,'13 J')])),
('teks_pelat + hitung',lambda x,t:(isi(x,60,40,900,280,(.8,.78,.7),1),teks_pelat(x,hitung(t,.2,2.2,828000,bulat=1000)+' KM/JAM',510,200,64,EMAS)))]
def main():
    B=[]
    for n,f in NN:
        baris=[]
        for t in(.7,1.5,2.9):
            b=np.zeros((360,W,4),np.uint8);b[:]=(14,8,6,255);g=C.ImageSurface(C.FORMAT_RGB24,W,360,data=memoryview(b.reshape(-1)),stride=W*4);x=C.Context(g);x.set_line_cap(C.LINE_CAP_ROUND)
            f(x,t);teks(x,n if t<1 else '',60,346,22,ABU);g.flush();baris.append(b[:,:,:3].copy())
        B.append(np.hstack(baris))
    cv2.imwrite('galeri.jpg',cv2.resize(np.vstack(B),None,fx=.55,fy=.55,interpolation=cv2.INTER_AREA),[1,90]);print('galeri.jpg',mesin.peringatan or '')
main()
