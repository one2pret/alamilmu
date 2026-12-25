"""Sampul Titik Ini Bumi: ukuran Bumi terhadap Matahari sesuai skala. Pakai tata letak kit."""
# gcc -O3 -march=native -ffast-math -shared -fPIC -DCX=830.f -DCY=1500.f ../render-claude/mat.c -o mat_sampul.so -lm
import sys,os,math,ctypes,json,numpy as np,cv2
D=os.path.dirname(os.path.abspath(__file__));KIT=os.environ.get('KIT',D+'/../../panduan-render/kit');sys.path.insert(0,KIT)
import sampul as K
lib=ctypes.CDLL(D+'/mat_sampul.so');b=np.empty((1920,1080,3),np.uint8);zoom=1.8;R=470*zoom
p=np.array([0,zoom,-9,-9,-9,1,2,1,9,1,1,1],np.float32);F=ctypes.POINTER(ctypes.c_float)
lib.gambar(p.ctypes.data_as(F),b.ctypes.data_as(ctypes.c_void_p))
s,x=K.konteks(np.ascontiguousarray(cv2.cvtColor(b,cv2.COLOR_RGB2BGRA)));K.gelapkan(x)
ex,ey=205,850;d=2*R/109.18;assert math.hypot(ex-830,ey-1500)>R+30
x.new_path();x.arc(ex,ey,d/2,0,7);x.set_source_rgb(.55,.85,1);x.fill()
x.new_path();x.arc(ex,ey,46,0,7);x.set_source_rgba(0,0,0,.8);x.set_line_width(20);x.stroke();x.new_path();x.arc(ex,ey,46,0,7);x.set_source_rgb(*K.KUNING);x.set_line_width(8);x.stroke()
K.panah(x,(330,655),(330,735),(300,790),(ex+62,ey-28))
J=json.load(open(D+'/sampul.json'));K.teks_sampul(x,J['pola'],J['atas'],J['bawah']);print('diameter Bumi',round(d,1),'px, Matahari',2*R);K.simpan(s,D+'/sampul.png')
