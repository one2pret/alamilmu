import numpy as np,cv2,math
g=np.random.default_rng(11)
def nz(n,f,rng):
    a=rng.random((f+3,f+3)).astype(np.float32);return cv2.resize(a,(n,n),interpolation=cv2.INTER_CUBIC)
def fb(n,f,k,rng):
    s=0;a=.5
    for i in range(k):s=s+a*nz(n,min(f*2**i,n-4),rng);a*=.5
    return s/(1-a*2)
# --- Bulan
N=1200;y,x=np.mgrid[0:N,0:N].astype(np.float32);X=(x-N/2+.5)/(N/2);Y=(y-N/2+.5)/(N/2);q=X*X+Y*Y;Z=np.sqrt(np.clip(1-q,0,1))
h=fb(N,40,5,g)*.012*N/100
rad=np.concatenate([g.uniform(40,95,9),g.uniform(16,40,60),g.uniform(6,16,420),g.uniform(3,6,1500)])
for r in rad:
    a=g.uniform(0,2*math.pi);d=math.sqrt(g.random())*.97;cx,cy=N/2+d*math.cos(a)*N/2,N/2+d*math.sin(a)*N/2;s=math.sqrt(1-d*d)*.85+.15
    R=int(r*1.7)+2;x0,x1,y0,y1=max(0,int(cx-R)),min(N,int(cx+R)),max(0,int(cy-R)),min(N,int(cy+R))
    dx=x[y0:y1,x0:x1]-cx;dy=y[y0:y1,x0:x1]-cy;u=(dx*math.cos(a)+dy*math.sin(a))/s;v=-dx*math.sin(a)+dy*math.cos(a);w=np.sqrt(u*u+v*v)/r
    h[y0:y1,x0:x1]+=r*.16*(np.where(w<1,(w**2-1)*.9,0)+np.exp(-((w-1)/.17)**2)*.55)
gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8;gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8
n=np.stack([X-gx*1.3,Y-gy*1.3,Z],-1);n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-6
L=np.array([-.55,-.5,.67]);L/=np.linalg.norm(L);sh=np.clip(n@L,0,1)
m=fb(N,3,5,g);mare=np.clip((m-.5)*7,0,1);alb=.86-.38*mare+.10*(fb(N,30,4,g)-.5)
v=np.clip(.05+1.12*sh**.85*alb,0,1);im=np.stack([v*255,v*250,v*240],-1);al=np.clip((1-np.sqrt(q))*N/2,0,1)
cv2.imwrite('bulan.png',np.dstack([im[...,::-1],al*255]).astype(np.uint8))
# --- korona gerhana total, jari-jari Bulan 300 di kanvas 2200
M=2200;K=M//2;yy,xx=np.mgrid[0:K,0:K].astype(np.float32);dx=(xx-K/2+.5)*2;dy=(yy-K/2+.5)*2;r=np.hypot(dx,dy);th=np.arctan2(dy,dx)
def ring(f,rng):    # noise melingkar
    a=rng.random(f).astype(np.float32);p=((th+math.pi)/(2*math.pi)*f)%f;i=p.astype(int);t=p-i;t=t*t*(3-2*t);return a[i%f]*(1-t)+a[(i+1)%f]*t
d=np.clip((r-300)/300,0,None);tw=th
st=.45*ring(9,g)+.3*ring(23,g)+.17*ring(67,g)+.13*ring(190,g)+.08*ring(520,g)
wing=.55+.45*np.cos(2*(th-.35))**2
I=1.15*np.exp(-d/.075)+.62*np.exp(-d/.26)*(.45+1.1*st)+.62*np.exp(-d/(.30+.85*wing*np.clip(st*1.9-.45,0,1.2)))*np.clip(st*2.3-.62,0,1.3)*wing
I*=np.clip((r-292)/8,0,1)*np.clip((1080-r)/250,0,1)
c=np.stack([I*.97,I*.985,I*1.06],-1)
for a0,w0,h0 in((.9,.05,26),(2.5,.035,18),(-1.9,.06,30),(-.5,.03,15)):    # prominensa merah muda
    dd=np.abs(np.angle(np.exp(1j*(th-a0))));p=np.exp(-(dd/w0)**2)*np.exp(-np.clip(r-300,0,None)/h0)*(r>296);c+=p[...,None]*np.array([1.0,.28,.42])*1.1
c=cv2.resize(np.clip(c,0,1.6),(M,M),interpolation=cv2.INTER_CUBIC);np.save('korona.npy',(np.clip(1-np.exp(-1.5*c),0,1)*255).astype(np.uint8))
# --- Bumi menghadap Indonesia
src=open('../../../panduan-render/kit/peta.py').read().split('def jenis')[0].replace("D,N=ras(lambda i:True),ras(lambda i:i==kode);","D=ras(lambda i:True);N=ras(lambda i:i==kode);")
import sys;sys.argv=['x'];ns={};exec(src,ns);D=ns['D'];HH,WW=D.shape
N=900;y,x=np.mgrid[0:N,0:N].astype(np.float32);X=(x-N/2+.5)/(N/2);Y=-(y-N/2+.5)/(N/2);q=X*X+Y*Y;Z=np.sqrt(np.clip(1-q,0,1))
la=np.degrees(np.arcsin(np.clip(Y,-1,1)));lo=112+np.degrees(np.arctan2(X,Z));px=(((lo+180)/360*WW)%WW).astype(int);py=np.clip((90-la)/180*HH,0,HH-1).astype(int)
land=cv2.GaussianBlur(D[py,px].astype(np.float32),(0,0),.8);aw=np.clip((fb(N,5,6,g)-.53)*5,0,1)*.75
sea=np.array([20,78,150.]);lan=np.array([70,128,72.]);c=sea+(lan-sea)*land[...,None];c=c+(np.array([240,246,255.])-c)*aw[...,None]
sh=np.clip(X*-.5+Y*.5+Z*.75,0,1)[...,None];c=c*(.10+1.05*sh)+np.array([70,140,255.])*((1-Z)**3)[...,None]*(.2+.8*sh)
cv2.imwrite('bumi.png',np.dstack([np.clip(c,0,255)[...,::-1],np.clip((1-np.sqrt(q))*N/2,0,1)*255]).astype(np.uint8))
k=np.load('korona.npy');a=cv2.resize(k[...,::-1],(600,600));b=cv2.resize(cv2.imread('bulan.png'),(600,600));e=cv2.resize(cv2.imread('bumi.png'),(600,600));cv2.imwrite('aset.png',np.hstack([a,b,e]))
