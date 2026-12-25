import numpy as np,wave
r=48000;t=np.arange(10*r)/r
x=sum(a*np.sin(2*np.pi*f*t+np.sin(2*np.pi*.13*t*k)) for k,(f,a) in enumerate([(55,.3),(82.4,.2),(110,.14),(164.8,.09),(220,.05)],1))
x*=np.minimum(1,t/.4+.3)*np.minimum(1,(10-t)/.6)
def ping(at,f,a,dec):
    s=int(at*r);u=np.arange(min(int(dec*6*r),len(t)-s))/r;x[s:s+len(u)]+=a*np.sin(2*np.pi*f*u)*np.exp(-u/dec)
ping(0,880,.35,.25)
def inv(v):  # kebalikan ease
    lo,hi=0,1
    for _ in range(40):
        m=(lo+hi)/2
        if m*m*(3-2*m)<v: lo=m
        else: hi=m
    return lo
for n in range(1,110,4): ping(3.6+3.2*inv((n-1)/108),700+n*6,.09,.03)
ping(6.8,1320,.3,.35);ping(7.4,660,.35,.5);ping(8.3,990,.2,.3)
x=x/np.abs(x).max()*.7
w=wave.open('a.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(r);w.writeframes((x*32767).astype(np.int16).tobytes())
