import json,numpy as np,cv2,glob
from fontTools.ttLib import TTFont
for w in (500,600,700):
    for fam in('barlow','barlow-semi-condensed'):
        f=TTFont(glob.glob(f'dl/fontsource-{fam}-5*/package/files/{fam}-latin-{w}-normal.woff2')[0]); f.flavor=None
        n=f"{fam.replace('-','')}{w}"
        for r in f['name'].names:
            if r.nameID in(1,16):r.string=n
            if r.nameID in(2,17):r.string='Regular'
            if r.nameID==4:r.string=n
        import os;os.makedirs('/root/.fonts',exist_ok=True); f.save(f'/root/.fonts/{n}.ttf')
        print(n,{c:(ord(c) in f.getBestCmap()) for c in '±°•·,'})
W,H=14400,7200
def load(p,o):
    j=json.load(open(p));T=j['transform'];sc=np.array(T['scale']);tr=np.array(T['translate'])
    A=[np.cumsum(np.array(a),0)*sc+tr for a in j['arcs']]
    ring=lambda r:np.concatenate([A[i] if i>=0 else A[~i][::-1] for i in r])
    res=[]
    for g in j['objects'][o]['geometries']:
        P=g.get('arcs',[]); P=[P] if g['type']=='Polygon' else P
        res.append((g.get('id'),[[ring(r) for r in p] for p in P]))
    return res
def ras(gs):
    m=np.zeros((H,W),np.uint8)
    for p in gs:
        if np.ptp(p[0][:,0])>300 and p[0][:,1].mean()>-60: continue
        cv2.fillPoly(m,[np.round(np.c_[(r[:,0]+180)/360*W,(90-r[:,1])/180*H]).astype(np.int32) for r in p],255)
    return m
c=load('dl/world-atlas-2.0.2/package/countries-10m.json','countries')
land=ras([p for i,P in c for p in P]); ind=ras([p for i,P in c if i=='360' for p in P])
rng=np.random.default_rng(3)
def pts(n,b=None):
    if b: lo=rng.uniform(b[0],b[1],n);la=np.degrees(np.arcsin(rng.uniform(np.sin(np.radians(b[2])),np.sin(np.radians(b[3])),n)))
    else:
        i=np.arange(n)+.5;j=rng.normal(0,.09,(2,n));la=np.degrees(np.arcsin(1-2*i/n));lo=(i*137.50776405+j[0]/np.maximum(.05,np.cos(np.radians(la)))+180)%360-180;la=np.clip(la+j[1],-90,90)
    y=np.clip(((90-la)/180*H).astype(int),0,H-1);x=np.clip(((lo+180)/360*W).astype(int),0,W-1)
    return la,lo,land[y,x]>0,ind[y,x]>0
G=pts(950000); R=pts(620000,(94,142,-12,7))
k=np.zeros(len(R[0]),int); k=np.where(R[3],2,np.where(R[2],1,0))
keep=k==2
la=np.r_[G[0],R[0][keep]];lo=np.r_[G[1],R[1][keep]]
kind=np.r_[np.where(G[3],2,np.where(G[2],1,0)),k[keep]]; reg=np.r_[np.zeros(len(G[0])),np.ones(keep.sum())]
print(len(la),np.bincount(kind),np.bincount(kind[len(G[0]):]))
np.savez('pts.npz',la=la.astype('f4'),lo=lo.astype('f4'),kind=kind.astype('i4'),reg=reg.astype('i4'))
