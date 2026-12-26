"""Pembuka: kamera mulai dekat Bumi, lalu mundur. Bumi dan Matahari diperbesar bersama, jadi skalanya tetap benar."""
# gcc -O3 -march=native -ffast-math -shared -fPIC mat2.c -o mat2.so -lm
import film as FM
from film import *
L2=ctypes.CDLL('./mat2.so');L2.pusat.argtypes=[ctypes.c_float]*2
Z0=5.0;PX,PY=430,800           # letak Bumi di frame 0
def lihat(n,q,redup=1.0,campur=None):   # q=0 dekat Bumi, q=1 bingkai biasa
    z=math.exp(math.log(Z0)*(1-q));x=PX+(EX-PX)*q;y=PY+(EY-PY)*q
    cx,cy=x+z*(CX-EX),y+z*(CY-EY)
    def g(t):
        p=np.array([t,z,-9,-9,-9,1,2,1,9,1,1,1],np.float32);b=np.empty((H,W,3),np.uint8);L2.pusat(cx,cy)
        L2.gambar(p.ctypes.data_as(FP),b.ctypes.data_as(ctypes.c_void_p));return b
    fr=g(n)
    if campur and campur[1]>0:fr=cv2.addWeighted(g(campur[0]),campur[1],fr,1-campur[1],0)
    if redup<1:fr=cv2.convertScaleAbs(fr,alpha=redup)
    return fr,x,y,z
def bola(fr,x,y,z):            # Bumi: sisi yang menghadap Matahari terang
    d=D*z;S_=8;m=int(d)+6;yy,xx=np.mgrid[0:m*S_,0:m*S_].astype(np.float32);c=m*S_/2;R_=d*S_/2
    u=(xx-c)/R_;v=(yy-c)/R_;q=u*u+v*v;w=np.sqrt(np.clip(1-q,0,1));l=np.hypot(CX-EX,CY-EY)
    s=np.clip(.35+.8*(u*(CX-EX)/l*.75+v*(CY-EY)/l*.75+w*.65),.3,1)
    k=e((z-1.5)/2);s=1-k+k*s
    im=np.zeros((m*S_,m*S_,4),np.float32);im[...,0]=130*s;im[...,1]=205*s;im[...,2]=255*s;im[...,3]=255*(q<1)
    im=cv2.resize(im,(m,m),interpolation=cv2.INTER_AREA);blit(fr,im.clip(0,255).astype(np.uint8),x,y)
def sasaran(fr,n,x,y,z,a,masuk=True):
    if a<=0:return
    r=max(38,D*z/2+26)
    if masuk and n<1.0:        # lingkaran mengecil ke Bumi: menarik mata
        q=e(n/.8);rr=r+300*(1-q);ell(fr,x,y,rr,rr,GOLD,7,a*(.35+.65*q))
    else:
        ell(fr,x,y,r,r,(0,0,0),15,a*.6);ell(fr,x,y,r,r,GOLD,7,a)
        k=(n%1.1)/1.1;ell(fr,x,y,r+75*k,r+75*k,GOLD,5,a*(1-k)*.8)
    blit(fr,spr('BUMI',46,GOLD),x,y-r-38,a)
