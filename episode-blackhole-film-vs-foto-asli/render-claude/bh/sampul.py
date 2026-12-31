import sys,os
D_=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.chdir(D_)
import importlib.util as u
q=u.spec_from_file_location('bhf','bh/film.py');g=u.module_from_spec(q);q.loader.exec_module(g)
sys.path.insert(0,os.environ.get('KIT','../../panduan-render/kit'));sys.modules.pop('sampul',None)
import sampul as K,cv2,numpy as np
fr=g.belah(g.lubang(6,0,1.12,960),g.foto(1.12,540,960),540,0);fr[:,537:543]=255
s,c=K.konteks(np.ascontiguousarray(cv2.cvtColor(fr,cv2.COLOR_RGB2BGRA)));K.gelapkan(c);K.teks_sampul(c,'cerita',['BLACK HOLE','MANA YANG ASLI?'],['KIRI ATAU KANAN?']);K.simpan(s,'bh/sampul.png')
