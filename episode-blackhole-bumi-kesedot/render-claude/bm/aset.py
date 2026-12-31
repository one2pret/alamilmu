# Bulan sesudah purnama (sisi terang kanan bawah) dan bola Mars, semua digambar kode
import numpy as np,cv2,math,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def nz(n,f,g):return cv2.resize(g.random((f+3,f+3)).astype(np.float32),(n,n),interpolation=cv2.INTER_CUBIC)
def fb(n,f,k,g):
    s=0;a=.5
    for i in range(k):s=s+a*nz(n,min(f*2**i,n-4),g);a*=.5
    return s/(1-a*2)
N=1000;y,x=np.mgrid[0:N,0:N].astype(np.float32);X=(x-N/2+.5)/(N/2);Y=(y-N/2+.5)/(N/2);q=X*X+Y*Y;Z=np.sqrt(np.clip(1-q,0,1));AL=np.clip((1-np.sqrt(q))*N/2,0,1)*255
g=np.random.default_rng(11);h=fb(N,40,5,g)*.10
rad=np.concatenate([g.uniform(34,70,6),g.uniform(14,34,45),g.uniform(5,14,380),g.uniform(2.5,5,1300)]);ray=np.zeros((N,N),np.float32)
for i,r in enumerate(rad):
    a=g.uniform(0,2*math.pi);d=math.sqrt(g.random())*.96;cx,cy=N/2+d*math.cos(a)*N/2,N/2+d*math.sin(a)*N/2;s=math.sqrt(1-d*d)*.85+.15
    R=int(r*1.7)+2;x0,x1,y0,y1=max(0,int(cx-R)),min(N,int(cx+R)),max(0,int(cy-R)),min(N,int(cy+R))
    dx=x[y0:y1,x0:x1]-cx;dy=y[y0:y1,x0:x1]-cy;u=(dx*math.cos(a)+dy*math.sin(a))/s;v=-dx*math.sin(a)+dy*math.cos(a);w=np.sqrt(u*u+v*v)/r
    h[y0:y1,x0:x1]+=r*.13*(np.where(w<1,(w**2-1)*.9,0)+np.exp(-((w-1)/.17)**2)*.55)
for cx,cy,r in((610,760,17),(690,430,11),(430,640,9)):    # kawah muda bergaris terang
    dx,dy=x-cx,y-cy;d=np.hypot(dx,dy);t=np.arctan2(dy,dx);n=np.interp(t,np.linspace(-math.pi,math.pi,61),np.r_[g.random(60),0]);ray+=np.clip(n-.55,0,1)*1.5*np.exp(-d/(r*8))+.8*np.exp(-(d/r/1.6)**2)
gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8
n=np.stack([X-gx*1.2,Y-gy*1.2,Z],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-6
m=fb(N,3,5,g);mare=np.clip((m-.49)*6,0,1);alb=np.clip(.95-.42*mare+.14*(fb(N,30,4,g)-.5)+.3*ray,0,1.15)
for k,nm in((.715,'bulan1'),(.61,'bulan2')):
    c=2*k-1;s=math.sqrt(1-c*c);L=np.array([s*.59,s*.81,c]);sh=np.clip(n@L,0,1)**.55*np.clip((X*L[0]+Y*L[1]+Z*L[2]+.02)/.10,0,1)
    v=np.clip(.035*alb+1.02*sh*alb,0,1);cv2.imwrite(nm+'.png',np.dstack([v*225,v*243,v*255,AL]).astype(np.uint8))
# --- Mars
g=np.random.default_rng(29);wx,wy=(fb(N,4,4,g)-.5)*260,(fb(N,4,4,g)-.5)*170
def wrp(a):return cv2.remap(a,x+wx,y+wy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
gel=wrp(fb(N,3,6,g));gel=np.clip((gel-.52)*7,0,1)*np.exp(-((Y-.12)/.42)**2);deb=wrp(fb(N,6,6,g));h=fb(N,10,4,g)*9
for r in np.concatenate([g.uniform(8,26,22),g.uniform(3,8,160)]):
    cx,cy=g.uniform(0,N,2);R=int(r*1.7)+2;x0,x1,y0,y1=max(0,int(cx-R)),min(N,int(cx+R)),max(0,int(cy-R)),min(N,int(cy+R));w=np.hypot(x[y0:y1,x0:x1]-cx,y[y0:y1,x0:x1]-cy)/r;h[y0:y1,x0:x1]+=r*.07*(np.where(w<1,(w**2-1)*.9,0)+np.exp(-((w-1)/.17)**2)*.5)
gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8;n=np.stack([X-gx,Y-gy,Z],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-6
L=np.array([.42,.30,.86]);L/=np.linalg.norm(L);sh=np.clip(n@L,0,1)**.8
c=np.array([226,120,62.])+(np.array([250,176,112.])-np.array([226,120,62.]))*np.clip((deb-.35)*2,0,1)[...,None];c=c*(1-.55*gel[...,None])
kut=np.clip((-Y-.86+.05*(deb-.5))/.025,0,1)[...,None];c=c+(np.array([246,244,240.])-c)*kut
c=c*(.04+1.05*sh)[...,None]+np.array([255,150,90.])*((1-Z)**4*sh)[...,None]*.45
cv2.imwrite('mars.png',np.dstack([np.clip(c,0,255)[...,::-1],AL]).astype(np.uint8))
o=[cv2.imread(f+'.png',-1) for f in('bulan1','bulan2','mars')];cv2.imwrite('aset.jpg',cv2.resize(np.hstack([(i[...,:3]*(i[...,3:]/255.)+np.array([60,26,14])*(1-i[...,3:]/255.)) for i in o]).astype(np.uint8),(1500,500),interpolation=cv2.INTER_AREA))
