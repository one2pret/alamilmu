import numpy as np,soundfile as sf,pyloudnorm as pl,subprocess
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly
sr=48000;N=int(43.7*sr);t=np.arange(N)/sr;rng=np.random.default_rng(7)
v,_=sf.read('../alamilmu/episode-galaksi-pos1/galaksi-pos1-narasi-brave.wav');v=np.stack([v,v],1) if v.ndim==1 else v;V=np.zeros((N,2));V[:len(v)]=v
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=sr,output='sos'),x,axis=0)
lp=lambda x,a,o=2:sosfilt(butter(o,a,'low',fs=sr,output='sos'),x,axis=0)
f=lambda m:440*2**((m-69)/12)
ch=[(0,[38,50,57,60,64,69,76]),(4.7,[34,46,53,57,62,65,72]),(12.5,[41,53,57,60,65,69,72]),(20.8,[31,43,50,58,62,65,74]),(29.1,[36,48,55,60,64,67,74]),(33.3,[33,45,52,57,60,64,71]),(37.4,[34,46,53,58,62,69,74]),(41.0,[38,50,57,60,64,69,76]),(43.7,[])]
M=np.zeros((N,2))
for i,(a,ns) in enumerate(ch[:-1]):
    b=ch[i+1][0];e=np.clip((t-a+.6)/1.8,0,1)*np.clip((b+1.1-t)/1.8,0,1);e=e*e*(3-2*e)
    if i==0:e=np.maximum(e,(t<1)*np.clip(t/.25,0,1)*.6)
    for m in ns:
        for d,pan in((-.05,.2),(.04,.8),(0,.5)):
            w=2*np.pi*f(m+d)*t+rng.uniform(0,6);s=np.sin(w)+.28*np.sin(2*w)+.12*np.sin(3*w)+.05*np.sin(5*w)
            s*=e*(.75+.25*np.sin(2*np.pi*(.07+.05*rng.random())*t+rng.uniform(0,6)))*(1 if m<45 else .55 if m<60 else .33)
            M[:,0]+=s*np.sqrt(1-pan);M[:,1]+=s*np.sqrt(pan)
# nada lonceng lembut mengikuti akor
for k in range(60):
    a=.4+k*.75
    if a>41.5:break
    ns=[c[1] for c,n in zip(ch,ch[1:]) if c[0]<=a<n[0]][0];m=ns[3+[0,2,1,3,2][k%5]]+12;i=int(a*sr);L=min(N-i,3*sr);u=np.arange(L)/sr
    s=(np.sin(2*np.pi*f(m)*u)+.3*np.sin(2*np.pi*f(m)*2.01*u)*np.exp(-u*4))*np.exp(-u*2.2)*np.clip(u/.01,0,1)*1.1;p=.3+.4*(k%2)
    M[i:i+L,0]+=s*np.sqrt(1-p);M[i:i+L,1]+=s*np.sqrt(p)
M+=lp(rng.normal(0,1,(N,2)),500)*1.0
u=np.arange(int(2.8*sr))/sr;ir=rng.normal(0,1,(len(u),2))*np.exp(-u*2.0)[:,None];ir=lp(ir,4500);ir/=np.sqrt((ir**2).sum(0))
rev=lambda x:np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
M=M+.5*rev(M);M=lp(M,5200);M-=.38*bp(M,900,3200,1)
S=np.zeros((N,2))
def add(a,s,p=.5,g=1):
    i=int(a*sr);L=min(N-i,len(s));S[i:i+L,0]+=g*s[:L]*np.sqrt(1-p);S[i:i+L,1]+=g*s[:L]*np.sqrt(p)
def whoosh(a,d,g):
    L=int(d*sr);x=np.linspace(0,1,L);n=rng.normal(0,1,L);o=np.zeros(L)
    for c,w in((260,0.25),(600,.5),(1300,.72)): o+=bp(n,c*.7,c*1.4)*np.exp(-((x-w)/.2)**2)
    add(a,o*np.sin(np.pi*x)**.7,.5,g)
def tick(a,m,p,g=.16):
    u=np.arange(int(.5*sr))/sr;add(a,(np.sin(2*np.pi*f(m)*u)+.4*np.sin(2*np.pi*f(m)*2.76*u))*np.exp(-u*16)*np.clip(u/.002,0,1),p,g)
def boom(a,g):
    u=np.arange(int(2.6*sr))/sr;ph=2*np.pi*np.cumsum(42+48*np.exp(-u*7))/sr;add(a,np.sin(ph)*np.exp(-u*2.1)*np.clip(u/.008,0,1),.5,g)
def rise(a,d,m0,m1,g):
    L=int(d*sr);x=np.linspace(0,1,L);add(a,np.sin(2*np.pi*np.cumsum(f(m0+(m1-m0)*x))/sr)*np.sin(np.pi*x)**.5,.5,g)
boom(0,.45);tick(.02,76,.7)
rise(.45,2.4,69,45,.05);whoosh(.4,2.4,.35);boom(2.85,.65);tick(2.85,72,.7)
rise(4.8,2.8,45,64,.045);whoosh(6.9,2.3,.35);tick(9.0,69,.5);rise(9.9,1.5,50,62,.045);tick(12.9,74,.5)
whoosh(15.1,2.0,.35);rise(17.2,2.9,50,69,.04);boom(20.1,.45);whoosh(20.6,1.9,.3);boom(23.1,.5)
for k in range(9): tick(24.75+.07*k,[76,79,81,83,84][k%5],.2+.07*k,.05)
tick(25.9,72,.5);whoosh(28.9,1.8,.3)
for k in range(1,21):
    x_=np.interp(k/20,[(lambda q:q**3*(q*(6*q-15)+10))(j/200) for j in range(201)],np.linspace(30.75,32.75,201));tick(float(x_),69+k%5*2,.5,.05)
boom(32.75,.5);tick(33.4,67,.3);whoosh(34.0,1.8,.35);tick(35.4,76,.5);whoosh(37.1,1.6,.3);rise(37.75,2.0,50,69,.045);boom(39.75,.55);tick(41.0,76,.6);tick(41.7,81,.5)
S=S+.35*rev(S)
mt=pl.Meter(sr);lu=mt.integrated_loudness;db=lambda x:10**(x/20)
LV=lu(V);M*=db(LV-3.5-lu(M))
env=np.sqrt(np.maximum(lp((V**2).mean(1),6,1),1e-9));dk=1-.22*np.clip(env/.06,0,1);M=M*dk[:,None];M*=db(LV-3.5-lu(M))
S*=db(LV-12)/db(lu(S)) 
fo=np.clip((43.7-t)/1.0,0,1)[:,None];X=V+(M+S)*fo
X=np.clip(X,-9,9)
def lim(X,c):
    U=np.abs(resample_poly(X,4,1,axis=0)).max(1).reshape(-1,4).max(1);g=np.minimum(1,c/np.maximum(U,1e-9))
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    return X*uniform_filter1d(minimum_filter1d(g,481),241)[:,None]
for _ in range(4):
    X*=db(-15.5-lu(X));Y=lim(X,db(-1.6));X=Y
sf.write('mix.wav',X,sr,subtype='PCM_24');print('narasi',LV,'musik',lu(M),'sfx',lu(S),'mix',lu(X),'peak',20*np.log10(np.abs(X).max()))
