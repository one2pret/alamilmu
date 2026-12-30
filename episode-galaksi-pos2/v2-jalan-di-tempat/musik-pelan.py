"""Dua musik latar asli (dibuat kode, bebas klaim). python3 bm/musik.py piano|kalimba -> bm/mix-<nama>.wav
Musik 8 LU di bawah narasi (dulu 3,5), tanpa bas di bawah 120 Hz, puncak -3 dBTP supaya tidak pecah setelah dikompres ulang TikTok."""
import sys,json,os,numpy as np,soundfile as sf,pyloudnorm as pl
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
from scipy.ndimage import minimum_filter1d,uniform_filter1d
F=os.path.dirname(os.path.abspath(__file__));J=sys.argv[1];n_=json.load(open(F+'/naskah.json'));DUR=n_['durasi'];sr=48000;N=int(DUR*sr);t=np.arange(N)/sr
v,s0=sf.read(F+'/pos2-v2-narasi-sampel2.wav');assert s0==sr;V=np.zeros((N,2));V[:len(v)]=v[:N,None];g=np.random.default_rng(5)
fl=lambda x,a,k,o=2:sosfilt(butter(o,a,k,fs=sr,output='sos'),x,axis=0);hz=lambda m:440*2**((m-69)/12);db=lambda x:10**(x/20);lu=pl.Meter(sr).integrated_loudness
M=np.zeros((N,2));S=np.zeros((N,2))
def add(B,a,s,p=.5,k=1):
    i=int(a*sr)
    if i<0 or i>=N:return
    L=min(N-i,len(s));B[i:i+L,0]+=k*s[:L]*np.sqrt(1-p);B[i:i+L,1]+=k*s[:L]*np.sqrt(p)
def piano(m,d=3.6,k=1):
    u=np.arange(int(d*sr))/sr;f=hz(m);s=sum(a*np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*u)*np.exp(-u*(.9+.55*h)*(f/260)**.35) for h,a in((1,1),(2,.42),(3,.17),(4,.08),(5,.035)));return k*s*np.clip(u/.006,0,1)*np.clip((d-u)/.4,0,1)
def kal(m,k=1):
    u=np.arange(int(1.6*sr))/sr;f=hz(m);return k*(np.sin(2*np.pi*f*u)*np.exp(-u*4.2)+.22*np.sin(2*np.pi*f*2*u)*np.exp(-u*7)+.16*np.sin(2*np.pi*f*5.4*u)*np.exp(-u*26))*np.clip(u/.003,0,1)
def pad(a,d,ns,k):
    L=int((d+2.4)*sr);u=np.arange(L)/sr;en=np.clip(u/1.8,0,1)*np.clip((d+2.4-u)/2.2,0,1);en=en*en*(3-2*en)
    for m in ns:
        for q,p in((-.05,.2),(.05,.8)):add(M,a,(np.sin(2*np.pi*hz(m+q)*u+g.uniform(0,6))+.18*np.sin(4*np.pi*hz(m+q)*u))*en,p,k)
if J=='piano':      # 64 ketuk/menit, C maj9 - A m9 - F maj9 - G6
    b=60/64;AK=[(48,55,64,71,74),(45,55,60,64,71),(53,57,60,64,67),(55,59,62,64,69)];ML=[(76,3),(79,2.5),(None,2.5),(74,3),(71,2),(72,3),(None,3),(76,2),(74,3),(67,3),(None,2),(69,3),(71,3),(None,3)]
    k=0;a=0.05
    while a<DUR:
        c=AK[k%4];pad(a,4*b,c[1:],.10)
        for i,x in enumerate((0,1,2,3,4,2,3,1)):add(M,a+i*b/2+g.normal(0,.008),piano(c[x],3.6,(.62 if i==0 else .40)+g.uniform(-.06,.06)),.36+.07*x)
        k+=1;a+=4*b
    a=4*b;i=0
    while a<DUR-3:
        m,d=ML[i%len(ML)]
        if m:add(M,a,piano(m,4,.42),.6)
        a+=d*b;i+=1
else:               # kalimba, 88 ketuk/menit, pentatonik G
    b=60/88;AK=[(55,59,62),(52,59,64),(60,64,67),(57,62,66)];PT=[(67,74,71,79,74,71,76,74),(64,71,76,79,71,67,74,71),(67,72,76,79,76,72,74,72),(66,74,69,78,74,69,76,74)]
    k=0;a=0.05
    while a<DUR:
        c=AK[k%4];pad(a,4*b,c,.13)
        for i,m in enumerate(PT[k%4]):
            if (k*3+i)%7!=5:add(M,a+i*b/2+g.normal(0,.006),kal(m,(.85 if i%4==0 else .55)+g.uniform(-.08,.08)),.3+.4*((i*3)%5)/4)
        add(M,a,kal(c[0]+0,.7),.5);add(M,a+2*b,kal(c[1],.5),.45)
        for i in range(8):
            if k>=2 and i%2:u=np.arange(int(.09*sr))/sr;add(M,a+i*b/2,fl(g.normal(0,1,len(u)),[4500,9000],'band')*np.exp(-u*48),.62,.10)
        k+=1;a+=4*b
u=np.arange(int(2.4*sr))/sr;ir=g.normal(0,1,(len(u),2))*np.exp(-u*2.4)[:,None];ir=fl(ir,4200,'low');ir/=np.sqrt((ir**2).sum(0));rev=lambda x:np.stack([fftconvolve(x[:,c],ir[:,c])[:N] for c in(0,1)],1)
M=M+.42*rev(M);M=fl(M,120,'high');M-=.30*fl(M,[1000,3200],'band',1)
# efek suara: tanpa dentuman rendah
def whoosh(a,d,k):
    L=int(d*sr);x=np.linspace(0,1,L);n=g.normal(0,1,L);o=sum(fl(n,[c*.7,c*1.4],'band')*np.exp(-((x-w)/.2)**2) for c,w in((350,.25),(700,.5),(1400,.72)));add(S,a,o*np.sin(np.pi*x)**.7,.5,k)
def klik(a,m,p,k):u=np.arange(int(.5*sr))/sr;add(S,a,(np.sin(2*np.pi*hz(m)*u)+.4*np.sin(2*np.pi*hz(m)*2.76*u))*np.exp(-u*16)*np.clip(u/.002,0,1),p,k)
def mekar(a,k):    # pengganti dentuman: akor lembut mekar
    u=np.arange(int(2.2*sr))/sr
    for m in(55,62,67,74):add(S,a,np.sin(2*np.pi*hz(m)*u)*np.exp(-u*1.9)*np.clip(u/.05,0,1),.5,k*.3)
PT={'whoosh':whoosh,'klik':lambda a,m,p,k:klik(a,m,p,k*3),'dentum':lambda a,k:mekar(a,k*1.6)}
for q in n_['sfx']:PT[q[0]](*q[1:])
S=S+.3*rev(S);S=fl(S,120,'high')
V=fl(V,75,'high');LV=lu(V);M*=db(LV-8-lu(M));en=np.sqrt(np.maximum(fl((V**2).mean(1),6,'low',1),1e-9));M*=(1-.25*np.clip(en/.06,0,1))[:,None];M*=db(LV-8-lu(M));S*=db(LV-15-lu(S))
X=V+(M+S)*(np.clip((DUR-t)/.9,0,1)*np.clip(t/.05,0,1))[:,None]
def lim(X,c):
    p=np.abs(resample_poly(X,4,1,axis=0)).max(1).reshape(-1,4).max(1);k=np.minimum(1,c/np.maximum(p,1e-9));return X*uniform_filter1d(minimum_filter1d(k,961),481)[:,None],k.min()
X*=db(-16-lu(X))
for _ in range(3):X,red=lim(X,db(-3.0));X*=db(-16-lu(X))
X,_=lim(X,db(-2.8));sf.write(f'{F}/mix-{J}.wav',X,sr,subtype='PCM_24')
print(J,'narasi',round(LV,1),'musik',round(lu(M),1),'mix',round(lu(X),1),'puncak',round(20*np.log10(abs(resample_poly(X,4,1,axis=0)).max()),2),'pemotongan limiter dB',round(20*np.log10(red),1))
