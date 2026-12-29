import sys,os
D_=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.chdir(D_);sys.path[:0]=[D_+'/bm',os.environ.get('KIT','../../panduan-render/kit')]
import importlib.util as u
q=u.spec_from_file_location('bmf','bm/film.py');g=u.module_from_spec(q);q.loader.exec_module(g)
sys.path.insert(0,os.environ.get('KIT','../../panduan-render/kit'));sys.modules.pop('sampul',None)
import sampul as K,cv2,numpy as np
fr=g.langit(1,60,1,0);g.halo(fr,650,1010,250,1);g.bola(fr,'bulan1',650,1010,250);g.titik(fr,215,930,s=2.4);g.ell(fr,215,930,72,72,g.GOLD,8,1)
s,c=K.konteks(np.ascontiguousarray(cv2.cvtColor(fr,cv2.COLOR_RGB2BGRA)));K.gelapkan(c);K.teks_sampul(c,'cerita',['TITIK ORANYE','DI DEKAT BULAN'],['ITU APA?']);K.simpan(s,'bm/sampul.png')
