import sys;sys.argv=['x','no'];sys.path.insert(0,'ger');sys.path.insert(0,'../../panduan-render/kit')
import importlib.util as u
q=u.spec_from_file_location('gf','ger/film.py');g=u.module_from_spec(q);q.loader.exec_module(g)
import sampul as K,cv2,numpy as np,math
fr=g.adegan_gerhana(1.0,540,985,325,700,850,334,abu=1.1,ts_=10.6)
s,c=K.konteks(np.ascontiguousarray(cv2.cvtColor(fr,cv2.COLOR_RGB2BGRA)));K.gelapkan(c);K.teks_sampul(c,'cerita',['MATAHARI SELEBAR','400 BULAN'],['KOK BISA KETUTUP?']);K.simpan(s,'tez/sampul.png')