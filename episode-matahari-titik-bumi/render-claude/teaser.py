import sys,subprocess

from film import *
import film as FM
TD=10.0
def bingkai(n):
    FM.CLK=n;fr=matahari(t=n);b=e((n-(TD-.6))/.6)
    if b>0:fr=cv2.addWeighted(matahari(t=n-TD),b,fr,1-b,0)
    penanda(fr,n,1,True)
    blit(fr,spr('TITIK INI BUMI',88,WHITE),CX,236,max(1-e((n-5.7)/.35),e((n-(TD-.5))/.45)))
    blit(fr,rumus('? × Bumi = Matahari',58),CX,960,win(n,2.9,5.6))
    a=win(n,5.9,TD-.55,.3)
    if a>0:
        c=int(round(1+45*e((n-6.0)/1.9)));o=fr.copy()
        cv2.rectangle(o,(CX-R-6,CY-15),(CX+R+6,CY+15),(6,8,18),-1)
        for i in range(c):cv2.circle(o,(int((CX-R+D*(i+.5))*16),CY*16),int(D/2*16),(150,215,255) if i%2==0 else (45,125,235),-1,cv2.LINE_AA,4)
        cv2.addWeighted(o,a,fr,1-a,0,fr)
        blit(fr,spr(str(c)+('...' if n>7.9 else ''),170,GOLD),CX,600,a)
        blit(fr,spr('SAMPAI BERAPA?',76,WHITE,bg=215),CX,890,win(n,7.8,TD-.55,.3))
        blit(fr,spr('Tebak di komentar. Jawabannya malam ini.',38,WHITE,bg=215),CX,1000,win(n,8.1,TD-.55,.3))
    src(fr,SK,1)
    if n<6.0:subs(fr,n)
    return fr
if sys.argv[1]=='cek':
    Image.fromarray(np.hstack([cv2.resize(bingkai(t),(324,576),interpolation=cv2.INTER_AREA) for t in(0,4.6,6.9,8.9,9.98)])).save('cek-teaser.png')
else:
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-preset','fast','-crf','19','-threads','1','-pix_fmt','yuv420p',sys.argv[3]],stdin=subprocess.PIPE)
    a=int(sys.argv[2])
    for n in range(a,a+300):p.stdin.write(bingkai(n/60).tobytes())
    p.stdin.close();p.wait()
