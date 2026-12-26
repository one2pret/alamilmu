import sys,subprocess
from pembuka import *
import film as FM
TD=10.0
def bingkai(n):
    FM.CLK=n
    q=e((n-1.5)/1.7)*(1-e((n-8.95)/1.05))
    red=.42+.58*e((n-3.1)/.7)*(1-e((n-8.95)/.9))
    fr,x,y,z=lihat(n,q,red,(n-TD,e((n-(TD-.8))/.8)))
    bola(fr,x,y,z);sasaran(fr,n,x,y,z,1-win(n,6.0,8.9,.3))
    blit(fr,spr('TITIK INI BUMI',88,WHITE),CX,236,max(1-e((n-5.7)/.35),e((n-(TD-.6))/.5)))
    blit(fr,rumus('? × Bumi = Matahari',58),CX,960,win(n,3.3,5.6))
    a=win(n,5.9,8.75,.3)
    if a>0:
        c=int(round(1+45*e((n-6.0)/1.5)));o=fr.copy()
        cv2.rectangle(o,(CX-R-6,CY-15),(CX+R+6,CY+15),(6,8,18),-1)
        for i in range(c):cv2.circle(o,(int((CX-R+D*(i+.5))*16),CY*16),int(D/2*16),(150,215,255) if i%2==0 else (45,125,235),-1,cv2.LINE_AA,4)
        cv2.addWeighted(o,a,fr,1-a,0,fr)
        blit(fr,spr(str(c)+('...' if n>7.5 else ''),170,GOLD),CX,600,a)
        blit(fr,spr('SAMPAI BERAPA?',76,WHITE,bg=215),CX,890,win(n,7.2,8.75,.3))
        blit(fr,spr('Tebak di komentar. Jawabannya malam ini.',38,WHITE,bg=215),CX,1000,win(n,7.3,8.75,.3))
    src(fr,SK,1)
    if n<6.0:subs(fr,n)
    return fr
if sys.argv[1]=='cek':
    Image.fromarray(np.vstack([np.hstack([cv2.resize(bingkai(t),(300,533),interpolation=cv2.INTER_AREA) for t in T]) for T in((0,.5,1.3,2.1,2.7),(3.4,4.8,8.2,9.4,9.98))])).save('cek-teaser.png')
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-threads','1','-pix_fmt','yuv420p',sys.argv[3]],stdin=subprocess.PIPE)
    a=int(sys.argv[2])
    for n in range(a,a+300):p.stdin.write(bingkai(n/60).tobytes())
    p.stdin.close();p.wait()
