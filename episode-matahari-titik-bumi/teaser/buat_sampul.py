"""Sampul teaser: berapa Bumi selebar ini? Ukuran Bumi sesuai skala. Pakai tata letak kit."""
# gcc -O3 -march=native -ffast-math -shared -fPIC -DCX=540.f -DCY=950.f ../render-claude/mat.c -o mat_sampul.so -lm
import sys,os,ctypes,json,numpy as np,cv2
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,os.environ.get('KIT',D+'/../../panduan-render/kit'))
import sampul as K
lib=ctypes.CDLL(D+'/mat_sampul.so');b=np.empty((1920,1080,3),np.uint8);CX,CY,R=540,950,470
p=np.array([0,1,-9,-9,-9,1,2,1,9,1,1,1],np.float32);F=ctypes.POINTER(ctypes.c_float)
lib.gambar(p.ctypes.data_as(F),b.ctypes.data_as(ctypes.c_void_p))
s,x=K.konteks(np.ascontiguousarray(cv2.cvtColor(b,cv2.COLOR_RGB2BGRA)));K.gelapkan(x)
d=2*R/109.18
x.set_source_rgba(.02,.03,.07,.92);x.rectangle(CX-R,CY-17,2*R,34);x.fill()
for i in range(46):
    x.new_path();x.arc(CX-R+d*(i+.5),CY,d/2,0,7);x.set_source_rgb(*((.6,.86,1) if i%2==0 else (.2,.5,.95)));x.fill()
for w,c in((24,(0,0,0,.85)),(11,(*K.KUNING,1))):       # garis ukur selebar Matahari
    x.set_source_rgba(*c);x.set_line_width(w);y=CY+75
    for q in((CX-R+8,y,CX+R-8,y),(CX-R+8,y-34,CX-R+8,y+34),(CX+R-8,y-34,CX+R-8,y+34)):x.move_to(*q[:2]);x.line_to(*q[2:]);x.stroke()
J=json.load(open(D+'/sampul.json'));K.teks_sampul(x,J['pola'],J['atas'],J['bawah']);K.simpan(s,D+'/sampul.png')
