import json,re,numpy as np,soundfile as sf
from pocketsphinx import Decoder,Config
x,sr=sf.read('n16.wav',dtype='int16')
S=[(0,4.6,"Terakhir kali Bumi berada di sisi galaksi ini, dinosaurus baru mulai muncul."),
(4.6,12.52,"Matahari tidak diam. Ia membawa Bumi, dan kamu, mengelilingi pusat Bima Sakti, sekitar delapan ratus ribu kilometer per jam."),
(12.52,20.8,"Dalam sehari, hampir dua puluh juta kilometer. Tapi galaksi begitu besar, satu putaran butuh sekitar dua ratus tiga puluh juta tahun."),
(20.8,29.16,"Kenapa tidak terasa? Karena kita semua jatuh bebas bersama. Bintang di sekitar kita pun melaju hampir searah, jadi langit tampak diam."),
(29.16,37.36,"Sejak lahir, Matahari baru menempuh sekitar dua puluh putaran. Seluruh sejarah manusia modern, hanya sekitar setengah derajat."),
(37.36,42.64,"Satu putaran lagi, kita kembali ke sisi ini. Menurutmu, siapa yang akan tinggal di Bumi?")]
M=[('ngg','NG G'),('ng','NG'),('ny','N Y'),('kh','K'),('sy','SH'),('ai$','AY'),('au','AW'),('a','AA'),('b','B'),('c','CH'),('d','D'),('e','EH'),('f','F'),('g','G'),('h','HH'),('i','IY'),('j','JH'),('k','K'),('l','L'),('m','M'),('n','N'),('o','OW'),('p','P'),('r','R'),('s','S'),('t','T'),('u','UW'),('w','W'),('y','Y')]
def g2p(w,schwa=False):
    o=[];i=0
    while i<len(w):
        for a,b in M:
            if a.endswith('$'):
                if w[i:]==a[:-1]: o.append(b);i+=len(a)-1;break
            elif w.startswith(a,i): o.append(b);i+=len(a);break
        else:i+=1
    s=' '.join(o)
    return s.replace('EH','AH') if schwa else s
out=[]
for si,(a,b,t) in enumerate(S):
    d=Decoder(Config(lm=None,loglevel='FATAL',beam=1e-80,wbeam=1e-60,pbeam=1e-80))
    ws=t.split(); k=[re.sub('[^a-z]','',w.lower()) for w in ws]
    for w in set(k):
        d.add_word('q'+w,g2p(w),True)
        if 'e' in w: d.add_word('q'+w+'(2)',g2p(w,True),True)
    d.set_align_text(' '.join('q'+w for w in k))
    d.start_utt(); d.process_raw(x[int(a*sr):int(b*sr)].tobytes(),full_utt=True); d.end_utt()
    segs=[s for s in d.seg() if s.word.startswith('q')]
    print(si,len(segs),len(ws))
    for w,s in zip(ws,segs):
        out.append([si,w,round(a+s.start_frame/100,2),round(a+(s.end_frame+1)/100,2)]); print(*out[-1][1:],end=' | ')
    print()
json.dump(out,open('words.json','w'))
