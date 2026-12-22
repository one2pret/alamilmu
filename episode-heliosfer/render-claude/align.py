import json,re,numpy as np,soundfile as sf
from pocketsphinx import Decoder,Config
x,sr=sf.read('n16.wav',dtype='int16')
S=[(0,5.8,"Hanya dua wahana yang pernah bekerja di luar gelembung raksasa ini. Dan kamu tinggal di dalamnya."),
(5.8,12.72,"Matahari terus meniupkan partikel ke segala arah, sekitar empat ratus kilometer per detik. Namanya angin surya."),
(12.72,20.2,"Angin itu mendesak gas antarbintang, sampai sekitar empat kali jarak Neptunus. Terbentuklah gelembung bernama heliosfer."),
(20.2,27.36,"Ini bukan dinding padat. Tapi sebagian besar sinar kosmik dari galaksi tertahan di sini, sebelum sampai ke planet-planet."),
(27.36,34.12,"Voyager satu butuh hampir tiga puluh lima tahun untuk menembus tepinya. Voyager dua menyusul enam tahun kemudian."),
(34.12,41.0,"Sekarang, Voyager satu lebih dari satu hari cahaya dari Bumi. Kalau kamu bisa mengirim satu pesan ke sana, apa isinya?")]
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
