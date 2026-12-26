import sys,subprocess,json
from pembuka4 import *
import film4 as FM
OFF=2.5;AKHIR=88.9;NDB=AKHIR+OFF        # detik v3 -> detik v4 = +OFF
W=json.load(open('kata_pembuka.json'));CB=[]
for a,b in((0,2),(2,8),(8,10),(10,11),(11,14),(14,17)):CB.append((W[a][2],W[b-1][3],' '.join(q[1] for q in W[a:b]),[q[2] for q in W[a:b]],0))
CL=FM.CH
def sub(fr,t,ch):
    FM.CH=ch;c=FM.CLK;FM.CLK=t;subs(fr,t);FM.CH=CL;FM.CLK=c
def judul(fr,a):blit(fr,spr('TITIK INI BUMI',88,WHITE),CX,236,a)
def bagian(fr,a):blit(fr,spr('BAGIAN 2 • JAWABANNYA',46,GOLD,bg=215),CX,1120,a)
def bingkai4(n):
    c=n-OFF                              # detik v3
    if n<9.2:
        FM.CLK=c if c>0 else 0
        q=e((n-1.35)/2.1);red=.42+.58*e((n-5.6)/.7)
        fr,x,y,z=lihat(c,q,red);bola(fr,x,y,z);sasaran(fr,n,x,y,z,1-e((n-8.8)/.35))
        judul(fr,1-e((n-8.6)/.35));bagian(fr,1-e((n-1.5)/.5))
        blit(fr,rumus('? × Bumi = Matahari',58),CX,960,win(n,5.9,8.6));src(fr,SK,1);sub(fr,n,CB);return fr
    if c<81.4:
        fr=FM.bingkai(c)
        if c>80.75:bola(fr,EX,EY,1);sasaran(fr,c-80.75,EX,EY,1,e((c-80.75)/.3))
        return fr
    FM.CLK=c;q=1-e((c-87.5)/1.35);red=1-.58*e((c-83.4)/.9)
    fr,x,y,z=lihat(c-GESER,q,red,(c-AKHIR-OFF,e((c-(AKHIR-.9))/.9)))
    bola(fr,x,y,z);sasaran(fr,c-80.75,x,y,z,1)
    b=e((c-(AKHIR-.7))/.6);judul(fr,b);bagian(fr,b)
    for a,bb,s in((80,83.4,SK),(83.8,87.3,'SUMBER ANGKA: NASA, UCAR'),(87.6,99,SK)):src(fr,s,win(c,a,bb,.25))
    subs(fr,c);return fr
if __name__=='__main__':
    if sys.argv[1]=='cek':
        T=[float(v) for v in sys.argv[2:]];im=[cv2.resize(bingkai4(t)[100:1400],(270,325),interpolation=cv2.INTER_AREA) for t in T];im+=[im[0]*0]*(-len(im)%7)
        Image.fromarray(np.vstack([np.hstack(im[i:i+7]) for i in range(0,len(im),7)])).save('cek-v4.png')
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3])
        p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-threads','1','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(bingkai4(n/60).tobytes())
        p.stdin.close();p.wait()
