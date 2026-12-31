import sys,os
D_=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.chdir(D_)
import importlib.util as u
q=u.spec_from_file_location('kbf','kb/film.py');f=u.module_from_spec(q);q.loader.exec_module(f)
sys.path.insert(0,os.environ.get('KIT','../../panduan-render/kit'));sys.modules.pop('sampul',None)
import sampul as K,cv2,numpy as np
fr=np.maximum(f.F.lubang(9,0,1.0,950),f.F.ruang(3));f.bumi(fr,845,1190,92)
for nm,at,bw in(('kesedot',['BLACK HOLE','BISA BIKIN BUMI'],['KESEDOT GAK YA?']),):
    s,c=K.konteks(np.ascontiguousarray(cv2.cvtColor(fr,cv2.COLOR_RGB2BGRA)));K.gelapkan(c);K.teks_sampul(c,'cerita',at,bw);K.simpan(s,f'kb/sampul-{nm}.png')
    if os.path.exists('kb/sampul-cek.jpg'):os.replace('kb/sampul-cek.jpg',f'kb/cek-{nm}.jpg')
