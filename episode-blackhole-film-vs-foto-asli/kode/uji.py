import ctypes,numpy as np,cv2,time
from concurrent.futures import ThreadPoolExecutor
L=ctypes.CDLL('/home/claude/fin3/bh/bh.so');f=ctypes.c_float
def bh(W=1080,H=1920,cx=540,cy=790,px=78,inc=.17,roll=.0,t=0,dop=0,s=1):
    w,h=W//s,H//s;o=np.zeros((h,w,3),np.float32);p=o.ctypes.data_as(ctypes.c_void_p);k=24
    with ThreadPoolExecutor(2) as X:list(X.map(lambda i:L.bh(p,w,h,f(cx/s),f(cy/s),f(px/s),f(inc),f(roll),f(t),f(dop),i,min(h,i+k)),range(0,h,k)))
    g=cv2.GaussianBlur(cv2.resize(o,(w//4,h//4),interpolation=cv2.INTER_AREA),(0,0),14/s);o=o+.42*cv2.resize(g,(w,h));o=(o.clip(0,1)*255).astype(np.uint8)
    return o if s==1 else cv2.resize(o,(W,H),interpolation=cv2.INTER_CUBIC)
if __name__=='__main__':
    a=time.time();A=bh(dop=0,roll=-.25);print(time.time()-a);B=bh(dop=1,roll=-.25)
    cv2.imwrite('/tmp/u.jpg',cv2.resize(np.hstack([A,B])[150:1400,:,::-1],(1296,750),interpolation=cv2.INTER_AREA))
