"""Sampul TikTok/Reels galaksi Pos 1. python3 sampul.py -> ../sampul/*.png  (butuh eng.so dan font Anton)
Memakai standar panduan-render/SAMPUL.md."""
import sys;sys.path.insert(0,"../../panduan-render/kit")
import sampul as S
import numpy as np, cairocffi as C
from ren import *
def galaksi(S,cx,cy,el=48,az=-90,gelap=.8):
    e,a=rd(el),rd(az);d=np.array([cos(e)*cos(a),cos(e)*sin(a),sin(e)]);r=nz(np.cross(-d,[0,0,1.]));u=np.cross(r,-d);c=(d,r,u,S,cx,cy,np.zeros(3),0.)
    P=np.array([*d,*r,*u,0,0,0,S,cx,cy,-230.,1.0,1.0,gelap,F0,3.,F0-rd(27)],'f4');lib.render(pf(P),pf(buf))
    s=C.ImageSurface(C.FORMAT_RGB24,W,H,data=memoryview(buf.reshape(-1)),stride=W*4);x=C.Context(s);x.set_line_cap(C.LINE_CAP_ROUND);return s,x,c
def haluskan(p):
    n=len(p);o=[]
    for i in range(n):
        a,b,c,d=[np.array(p[(i+k)%n],float) for k in(-1,0,1,2)]
        for t in np.linspace(0,1,14,endpoint=False):o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o
BADAN=[(938,222),(905,182),(850,150),(800,138),(755,158),(722,208),(684,268),(620,300),(500,296),(395,292),(290,306),(150,300),(20,262),(-90,205),(20,300),(150,352),(280,392),(370,440),(470,452),(570,436),(650,404),(715,350),(765,285),(812,252),(870,248),(925,240)]
ANGGOTA=[[(372,372,74),(452,505,42),(372,622,22),(408,728,17),(452,752,13),(512,756,7)],[(410,380,66),(392,520,38),(282,618,20),(300,728,15),(338,752,12),(398,757,6)],[(628,388,24),(652,452,14),(706,470,10),(728,500,6)],[(600,392,20),(606,462,12),(658,488,8),(676,516,5)]]
def dino(ox,oy,s):
    def g(x):
        x.save();x.translate(ox,oy);x.scale(s,s);x.translate(0,-757);x.new_path()
        for i,p in enumerate(haluskan(BADAN)):(x.line_to if i else x.move_to)(*p)
        x.close_path();x.fill()
        for A in ANGGOTA:
            for (a,b,r),(c,d,q) in zip(A,A[1:]):
                for t in np.linspace(0,1,60):x.new_path();x.arc(a+(c-a)*t,b+(d-b)*t,r+(q-r)*t,0,7);x.fill()
        x.restore()
    return g
def tanah(x,y):
    x.new_path();x.arc(540,y+2600,2600,0,7);g=C.LinearGradient(0,y,0,y+260);g.add_color_stop_rgb(0,.06,.07,.09);g.add_color_stop_rgb(1,.01,.012,.018);x.set_source(g);x.fill_preserve();x.set_source_rgba(1,.8,.4,.7);x.set_line_width(4);x.stroke()
def A():
    s,x,c=galaksi(15,540,770,gelap=0);arc(x,c,0,2*pi,GOLD,.8,4,240);S.gelapkan(x);q=ringp(F0,c);S.tanda(x,q)
    S.panah(x,(930,635),(1010,720),(1005,q[1]-120),(q[0]+60,q[1]-40));tanah(x,1232);S.siluet(x,dino(70,1240,.56))
    S.teks_sampul(x,'cerita',['Terakhir kali','Bumi di sini,'],['Dinosaurus','baru muncul']);return s
def B():
    s,x,c=galaksi(16.5,500,990,el=40,az=-104,gelap=0);arc(x,c,0,2*pi,GOLD,.55,4,240);S.gelapkan(x)
    a=F0-.25;comet(x,c,a,1.5,S.KUNING,1,15,18);q=ringp(a,c);S.tanda(x,q);S.baris(x,'KAMU',q[1]+140,88,S.PUTIH,q[0]+10)
    S.teks_sampul(x,'angka',['Kamu sedang melaju','828.000','km/jam'],['Kenapa tidak terasa?']);return s
if __name__=='__main__':
    for f,n in((A,'a-dinosaurus'),(B,'b-828000')):S.masalah.clear();S.simpan(f(),f'../sampul/{n}.png')
