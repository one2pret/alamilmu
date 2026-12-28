# Teaser gerhana 14 dtk: dua kalimat pertama video penuh, lalu Bulan membesar lagi dan pertanyaannya ditinggal terbuka
import sys,os,subprocess
D_=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,D_);sys.path.insert(0,D_+'/ger')
import film as F
from film import np,cv2,math,Image,e,win,W,H,CX,GOLD,WHITE,EX,EY
ND=14.0;F.CHG[:]=[c for c in F.CHG if c[0]<11]
def frame(t):
    if t<10.75:return F.frame(t)
    q=1-e((t-10.75)/.95);g=e((t-12.85)/1.15);k0=F.pembuka(0)
    R_=425+45*q;r=math.exp(math.log(437)*(1-q)+math.log(470/400.4)*q);d=250*g;a=-.72
    sx,sy=540,790+10*q;mx=540+(EX-540)*q+math.cos(a)*d;my=790+(EY-790)*q+math.sin(a)*d
    ts=t*.6+10 if t<12.3 else (t-ND)*.6+10
    k=e((t-11.5)/.5);fr=None              # korona muncul pelan saat Bulan menutup penuh
    if k<1:
        fr=F.matahari2(ts,sx,sy,R_,1)
        if r>14:F.bulan_gelap(fr,mx,my,r,.95)
        else:cv2.circle(fr,(int(mx*16),int(my*16)),max(16,int(r*16)),(235,235,240),-1,cv2.LINE_AA,4)
    if k>0:
        g2=F.adegan_gerhana(t,sx,sy,R_,mx,my,max(r,R_+4) if t<12.8 else r,abu=.95,ts_=ts);fr=g2 if k>=1 else cv2.addWeighted(g2,k,fr,1-k,0)
    v=win(t,11.15,ND+1,.2);F.big(fr,'KOK BISA? TEBAK DULU!',236,v,78);F.blit(fr,F.spr('JAWABANNYA NANTI 18.30',58,GOLD),CX,336,v)
    F.src(fr,F.AMAN,win(t,11.2,99,.25))
    z=e((t-13.75)/.25)
    if z>0:fr=cv2.addWeighted(F.frame(0),z,fr,1-z,0)
    return fr
if __name__=='__main__':
    if sys.argv[1]=='cek':
        im=[cv2.resize(frame(float(v))[60:1760],(243,382),interpolation=cv2.INTER_AREA) for v in sys.argv[2:]];im+=[im[0]*0]*(-len(im)%8)
        Image.fromarray(np.vstack([np.hstack(im[i:i+8]) for i in range(0,len(im),8)])).save('tez/cek.png')
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-threads','1','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(frame(n/60).tobytes())
        p.stdin.close();p.wait()
