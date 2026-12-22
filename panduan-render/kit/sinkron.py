"""Waktu tiap kata dari narasi. python3 sinkron.py <folder episode> -> kata.json"""
import sys,json,re,subprocess,numpy as np
from pocketsphinx import Decoder,Config
f=sys.argv[1];n=json.load(open(f+'/naskah.json'));sr=16000
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'/'+n['narasi'],'-ac','1','-ar',str(sr),'-f','s16le','-'],capture_output=True,check=True).stdout,'<i2')
M=[('ngg','NG G'),('ng','NG'),('ny','N Y'),('kh','K'),('sy','SH'),('ai$','AY'),('au','AW'),('a','AA'),('b','B'),('c','CH'),('d','D'),('e','EH'),('f','F'),('g','G'),('h','HH'),('i','IY'),('j','JH'),('k','K'),('l','L'),('m','M'),('n','N'),('o','OW'),('p','P'),('q','K'),('r','R'),('s','S'),('t','T'),('u','UW'),('v','F'),('w','W'),('x','K S'),('y','Y'),('z','Z')]
def bunyi(w):
    o=[];i=0
    while i<len(w):
        for a,b in M:
            if a[-1]=='$':
                if w[i:]==a[:-1]:o.append(b);i+=len(a)-1;break
            elif w.startswith(a,i):o.append(b);i+=len(a);break
    return ' '.join(o)
out=[]
for si,s in enumerate(n['adegan']):
    a,b=s['mulai'],s['selesai'];ws=s['teks'].split();k=[re.sub('[^a-z]','',w.lower()) for w in ws]
    assert all(k),f'adegan {si+1}: tulis angka dengan huruf ("dua puluh", bukan "20")'
    d=Decoder(Config(lm=None,loglevel='FATAL',beam=1e-80,wbeam=1e-60,pbeam=1e-80))
    for w in set(k):
        d.add_word('q'+w,bunyi(w),True)
        if 'e' in w:d.add_word('q'+w+'(2)',bunyi(w).replace('EH','AH'),True)
    d.set_align_text(' '.join('q'+w for w in k));d.start_utt();d.process_raw(x[int(a*sr):int(b*sr)].tobytes(),full_utt=True);d.end_utt()
    g=[q for q in d.seg() if q.word.startswith('q')];assert len(g)==len(ws),f'adegan {si+1}: {len(g)} dari {len(ws)} kata cocok; cek batas waktu atau teks'
    for w,q in zip(ws,g):out.append([si,w,round(a+q.start_frame/100,2),round(a+(q.end_frame+1)/100,2)])
json.dump(out,open(f+'/kata.json','w'));print(len(out),'kata');print(' | '.join(f'{w[1]} {w[2]}' for w in out))
