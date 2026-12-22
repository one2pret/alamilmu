"""Musik ambient + SFX + narasi -> mix.wav (-15,5 LUFS, musik 3,5 LU di bawah narasi).
python3 suara.py <folder episode>
SFX di naskah.json: ["whoosh",detik,lama,kuat] ["klik",detik,nada,pan,kuat] ["dentum",detik,kuat] ["naik",detik,lama,nada awal,nada akhir,kuat]"""
import sys,json,numpy as np,soundfile as sf,pyloudnorm as pl
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
F_=sys.argv[1];n_=json.load(open(F_+'/naskah.json'));DUR=n_['durasi']
v,sr=sf.read(F_+'/'+n_['narasi']);v=np.stack([v,v],1) if v.ndim==1 else v
if sr!=48000:v=resample_poly(v,48000,sr,axis=0);sr=48000
N=int(DUR*sr);t=np.arange(N)/sr;rng=np.random.default_rng(7);V=np.zeros((N,2));V[:min(N,len(v))]=v[:N]
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=sr,output='sos'),x,axis=0)
lp=lambda x,a,o=2:sosfilt(butter(o,a,'low',fs=sr,output='sos'),x,axis=0)
f=lambda m:440*2**((m-69)/12)
AK=[[38,50,57,60,64,69,76],[34,46,53,57,62,65,72],[41,53,57,60,65,69,72],[31,43,50,58,62,65,74],[36,48,55,60,64,67,74],[33,45,52,57,60,64,71]]
ch=[(q['mulai'] if i else 0,q.get('akor') or AK[i%6]) for i,q in enumerate(n_['adegan'])]+[(DUR,[])]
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
for k in range(400):
    a=.4+k*.75
    if a>DUR-2.2:break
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
J={'whoosh':whoosh,'klik':tick,'dentum':boom,'naik':rise}
for q in n_.get('sfx',[]):J[q[0]](*q[1:])
S=S+.35*rev(S)
mt=pl.Meter(sr);lu=mt.integrated_loudness;db=lambda x:10**(x/20)
LV=lu(V);M*=db(LV-3.5-lu(M))
env=np.sqrt(np.maximum(lp((V**2).mean(1),6,1),1e-9));dk=1-.22*np.clip(env/.06,0,1);M=M*dk[:,None];M*=db(LV-3.5-lu(M))
if np.abs(S).max()>1e-6 and np.isfinite(lu(S)):S*=db(LV-12-lu(S))
fo=np.clip((DUR-t)/1.0,0,1)[:,None];X=V+(M+S)*fo
X=np.clip(X,-9,9)
def lim(X,c):
    U=np.abs(resample_poly(X,4,1,axis=0)).max(1).reshape(-1,4).max(1);g=np.minimum(1,c/np.maximum(U,1e-9))
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    return X*uniform_filter1d(minimum_filter1d(g,481),241)[:,None]
for _ in range(4):
    X*=db(-15.5-lu(X));Y=lim(X,db(-1.6));X=Y
sf.write(F_+'/mix.wav',X,sr,subtype='PCM_24');print('narasi',LV,'musik',lu(M),'sfx',lu(S),'mix',lu(X),'peak',20*np.log10(np.abs(X).max()))
