import sys;sys.argv=['x','no'];sys.path.insert(0,'ger');sys.path.insert(0,'../../panduan-render/kit')
import importlib.util as u
q=u.spec_from_file_location('gf','ger/film.py');g=u.module_from_spec(q);q.loader.exec_module(g)
import sampul as K,cv2,numpy as np,math
r=330;x,y=540,985;fr=np.zeros((1920,1080,3),np.uint8);fr[:]=(3,4,10);g.bintang(fr,.9,1);g.korona(fr,x,y,r,1,1);g.bulan_gelap(fr,x,y,r,1.3)
a=-.55;g.kilat(fr,x+math.cos(a)*(r+1),y+math.sin(a)*(r+1),1.6,2.1)
s,c=K.konteks(np.ascontiguousarray(cv2.cvtColor(fr,cv2.COLOR_RGB2BGRA)));K.gelapkan(c);K.teks_sampul(c,'cerita',['BULAN KECIL','KOK BISA MENUTUP'],['MATAHARI?']);K.simpan(s,'ger/sampul.png')
