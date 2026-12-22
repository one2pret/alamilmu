"""python3 buat.py <folder> cek 0 2.5 4     -> lembar gambar diam (SELALU lakukan ini dulu)
python3 buat.py <folder> render           -> video final"""
import sys,os,subprocess,importlib.util,multiprocessing as mp,json
import mesin as m
F=os.path.abspath(sys.argv[1])
def muat():
    q=importlib.util.spec_from_file_location('adegan',F+'/adegan.py');a=importlib.util.module_from_spec(q);q.loader.exec_module(a);return a
def kerja(j):E=m.Episode(F);E.render(muat(),*j)
if __name__=='__main__':
    E=m.Episode(F);ad=muat()
    if sys.argv[2]=='cek':
        import cv2,numpy as np
        I=[cv2.resize(E.frame(ad,float(t))[:,:,:3],(540,960),interpolation=cv2.INTER_AREA) for t in sys.argv[3:]]
        while len(I)%4:I.append(np.zeros_like(I[0]))
        cv2.imwrite(F+'/lembar-cek.jpg',np.vstack([np.hstack(I[i:i+4]) for i in range(0,len(I),4)]));print('lembar-cek.jpg')
        for w in sorted(m.peringatan):print(w)
    else:
        n=min(os.cpu_count(),6);tot=round(E.dur*m.FPS);pot=[0]
        for i in range(1,n):
            c=round(m.FPS*min(E.kf,key=lambda q:abs(q-E.dur*i/n)))
            if c>pot[-1]:pot.append(c)
        pot.append(tot);js=[(a,b,f'{F}/bag{i}.mp4') for i,(a,b) in enumerate(zip(pot,pot[1:]))]
        with mp.get_context('spawn').Pool(len(js)) as p:p.map(kerja,js)
        open(F+'/bag.txt','w').write(''.join(f"file '{j[2]}'\n" for j in js));o=f"{F}/{E.n['nama']}.mp4"
        subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',F+'/bag.txt','-i',F+'/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(E.dur),'-movflags','+faststart',o],check=True)
        for j in js:os.remove(j[2])
        os.remove(F+'/bag.txt');print(o)
