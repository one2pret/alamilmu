"""Sampul TikTok/Reels galaksi Pos 1. python3 sampul.py -> ../sampul/*.png  (butuh eng.so dan font Anton)
Semua teks penting ada di y 420-1500 (tetap utuh di potongan kotak) dan x 70-1010."""
import ren, numpy as np, cairocffi as C
from ren import *
def anton(x,s,px,py,maxw,col,al='c',size=None,sh=True):
    x.select_font_face('Anton');x.set_font_size(100);e=x.text_extents(s);sz=size or 100*maxw/e[2];x.set_font_size(sz);e=x.text_extents(s)
    X=px-e[2]/2-e[0] if al=='c' else px-e[0]
    if sh:
        x.move_to(X,py);x.text_path(s);x.set_line_join(C.LINE_JOIN_ROUND);x.set_source_rgba(0,0,0,.55);x.set_line_width(26);x.stroke_preserve();x.set_source_rgba(0,0,0,.9);x.set_line_width(12);x.stroke()
    x.move_to(X,py);x.set_source_rgb(*col);x.show_text(s);return sz,-e[1],e[2]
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
def dino(x,ox,oy,s,col,dx=0,dy=0):
    x.save();x.translate(ox+dx,oy+dy);x.scale(s,s);x.translate(0,-757);x.set_source_rgb(*col);x.new_path()
    for i,p in enumerate(haluskan(BADAN)):(x.line_to if i else x.move_to)(*p)
    x.close_path();x.fill()
    for g in ANGGOTA:
        for (a,b,r),(c,d,q) in zip(g,g[1:]):
            for t in np.linspace(0,1,60):x.new_path();x.arc(a+(c-a)*t,b+(d-b)*t,r+(q-r)*t,0,7);x.fill()
    x.restore()
def gelapkan(x,y0,y1,a0,a1):
    g=C.LinearGradient(0,y0,0,y1);g.add_color_stop_rgba(0,0,0,.02,a0);g.add_color_stop_rgba(1,0,0,.02,a1);x.set_source(g);x.rectangle(0,min(y0,y1),W,abs(y1-y0));x.fill()
KUN=(1,.80,.22)
def bumi_dan_dino(x,y,skala,ox):
    x.new_path();x.arc(540,y+2600,2600,0,7);g=C.LinearGradient(0,y,0,y+260);g.add_color_stop_rgb(0,.06,.07,.09);g.add_color_stop_rgb(1,.01,.012,.018);x.set_source(g);x.fill_preserve();x.set_source_rgba(1,.8,.4,.7);x.set_line_width(4);x.stroke()
    yy=y+(ox+300*skala-540)**2/5200+6;dino(x,ox,yy,skala,(1,.83,.42),6,-7);dino(x,ox,yy,skala,(.012,.016,.024))
def titik(x,c,a,r=44):
    q=ringp(a,c);sunglow(x,q,16);x.new_path();x.arc(q[0],q[1],r,0,7);x.set_source_rgb(*KUN);x.set_line_width(8);x.stroke();return q
def A():
    s,x,c=galaksi(15.5,540,800,gelap=0);arc(x,c,0,2*pi,GOLD,.8,4,240);gelapkan(x,0,300,.6,.6);gelapkan(x,300,700,.6,0)
    q=titik(x,c,F0)
    x.set_source_rgb(*KUN);x.set_line_width(12);x.new_path();x.move_to(930,650);x.curve_to(1015,740,1010,q[1]-130,q[0]+62,q[1]-44);x.stroke();arrow(x,(q[0]+88,q[1]-64),-.80,.60,30,KUN,1,12)
    bumi_dan_dino(x,1318,.60,70)
    anton(x,'TERAKHIR KALI',540,412,0,WHT,size=150);anton(x,'BUMI DI SINI,',540,622,0,KUN,size=196)
    anton(x,'DINOSAURUS',540,1512,0,WHT,size=168);anton(x,'BARU MUNCUL',540,1650,0,KUN,size=118)
    return s,x
def B():
    s,x,c=galaksi(16.5,500,1010,el=40,az=-104,gelap=0);arc(x,c,0,2*pi,GOLD,.55,4,240);gelapkan(x,0,300,.65,.65);gelapkan(x,300,860,.65,0);gelapkan(x,1300,1920,0,.8)
    a=F0-.25;comet(x,c,a,1.5,KUN,1,15,18);q=titik(x,c,a);g=ringp(a-.01,c);m=hypot(g[0]-q[0],g[1]-q[1]);u=(g[0]-q[0])/m,(g[1]-q[1])/m
    anton(x,'KAMU',q[0]+10,q[1]+150,0,WHT,size=88)
    anton(x,'KAMU SEDANG MELAJU',540,390,0,WHT,size=122);anton(x,'828.000',540,642,0,KUN,size=236);anton(x,'KM/JAM',540,790,0,KUN,size=122)
    anton(x,'KENAPA TIDAK TERASA?',540,1600,0,WHT,size=112);return s,x
def simpan(s,n):s.flush();s.write_to_png(f'../sampul/{n}.png')
if __name__=='__main__':
    s,x=A();simpan(s,'a-dinosaurus');s,x=B();simpan(s,'b-828000')
