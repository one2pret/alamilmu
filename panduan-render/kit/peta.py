"""Sekali saja: titik peta dunia (Natural Earth, domain publik) -> peta.npz. Argumen: kode negara yang disorot (360 = Indonesia) dan kotak lon/lat rapat."""
import sys,json,os,subprocess,tempfile,glob,numpy as np,cv2
kode=sys.argv[1] if len(sys.argv)>1 else '360';KT=(94,142,-12,7) if kode=='360' else tuple(map(float,sys.argv[2:6])) if len(sys.argv)>5 else None
T=tempfile.mkdtemp();subprocess.run('npm pack world-atlas@2 --silent && tar xzf *.tgz',shell=True,cwd=T,check=True,stdout=subprocess.DEVNULL)
j=json.load(open(T+'/package/countries-10m.json'));s=np.array(j['transform']['scale']);o=np.array(j['transform']['translate']);A=[np.cumsum(np.array(a),0)*s+o for a in j['arcs']];W,H=14400,7200
def ras(pilih):
    m=np.zeros((H,W),np.uint8)
    for g in j['objects']['countries']['geometries']:
        if not pilih(g.get('id')):continue
        P=g.get('arcs',[]);P=[P] if g['type']=='Polygon' else P
        for p in P:
            R=[np.concatenate([A[i] if i>=0 else A[~i][::-1] for i in r]) for r in p]
            if np.ptp(R[0][:,0])>300 and R[0][:,1].mean()>-60:continue   # poligon yang memotong bujur 180
            cv2.fillPoly(m,[np.round(np.c_[(r[:,0]+180)/360*W,(90-r[:,1])/180*H]).astype(np.int32) for r in R],1)
    return m
D,N=ras(lambda i:True),ras(lambda i:i==kode);g=np.random.default_rng(3)
def jenis(la,lo):y=np.clip(((90-la)/180*H).astype(int),0,H-1);x=np.clip(((lo+180)/360*W).astype(int),0,W-1);return np.where(N[y,x]>0,2,np.where(D[y,x]>0,1,0))
n=900000;la=np.degrees(np.arcsin(g.uniform(-1,1,n)));lo=g.uniform(-180,180,n);q=jenis(la,lo)
if KT:
    m=600000;l2=np.degrees(np.arcsin(g.uniform(np.sin(np.radians(KT[2])),np.sin(np.radians(KT[3])),m)));o2=g.uniform(KT[0],KT[1],m);q2=jenis(l2,o2);ok=q2==2;ok0=q!=2;la,lo,q=np.r_[la[ok0],l2[ok]],np.r_[lo[ok0],o2[ok]],np.r_[q[ok0],q2[ok]]
np.savez(os.path.dirname(os.path.abspath(__file__))+'/peta.npz',la=la.astype('f4'),lo=lo.astype('f4'),jenis=q.astype('i4'));print(len(la),'titik; disorot',int((q==2).sum()))
