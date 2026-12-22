"""Alat bantu bersama: kamera, teks, subtitle, label, encode. Episode cukup menulis adegan.py"""
import os,json,ctypes,subprocess,numpy as np,cairocffi as C
from math import *
DI=os.path.dirname(os.path.abspath(__file__))
_l=ctypes.CDLL(DI+'/partikel.so');_p=lambda a:a.ctypes.data_as(ctypes.c_void_p)
W,H,FPS=1080,1920,60
EMAS=(1,.75,.26);BIRU=(.5,.82,1);PUTIH=(.97,.97,.95);ABU=(.62,.68,.74);HIJAU=(.52,.93,.62);KORAL=(1,.52,.42)
AMAN=(50,1000,1250)   # batas kiri, kanan, bawah untuk teks penting
peringatan=set()
def jepit(x):return max(0,min(1,x))
def ease(a,b,t):          # gerak halus dari detik a ke b, hasil 0..1
    x=jepit((t-a)/(b-a));return x*x*x*(x*(6*x-15)+10)
def muncul(a,d,t):return 1-(1-jepit((t-a)/d))**3
def tampil(a,b,t):return muncul(a,.35,t)*(1-ease(b,b+.35,t))   # muncul di a, hilang di b
def kunci(K,t):           # K=[(mulai,selesai,nilai),...]
    for(a,b,u),(c,d,v) in zip(K,K[1:]):
        if t<d:return u if t<c else u+(v-u)*ease(c,d,t)
    return K[-1][2]
satuan=lambda v:np.asarray(v,float)/np.linalg.norm(v)
def buat_kamera(azimut,tinggi,skala,cx=510,cy=760,target=(0,0,0)):
    a,e=radians(azimut),radians(tinggi);d=np.array([cos(e)*cos(a),cos(e)*sin(a),sin(e)]);r=satuan(np.cross(-d,[0,0,1.]))
    return d,r,np.cross(r,-d),np.asarray(target,float),skala,cx,cy
def proyeksi(p,k):        # titik 3D -> piksel (x,y,terlihat)
    d,r,u,g,S,cx,cy=k;p=np.asarray(p,float)-g;D=2600/S;q=D-p@d;s=S*D/max(q,D*.06);return cx+s*(p@r),cy-s*(p@u),q>D*.08
def teks(x,s,px,py,ukuran,warna,a=1,tebal=600,rapat=False,rata='l',jarak=0):
    if a<=.004:return 0
    x.select_font_face(f"barlow{'semicondensed' if rapat else ''}{tebal}");x.set_font_size(ukuran)
    ws=[x.text_extents(c)[4] for c in s];tw=sum(ws)+jarak*(len(s)-1);px-=tw/2 if rata=='c' else tw if rata=='r' else 0
    if a>.5 and(px<AMAN[0] or px+tw>AMAN[1] or py>AMAN[2]):peringatan.add(f'KELUAR ZONA AMAN: "{s}" x={px:.0f}-{px+tw:.0f} y={py:.0f}')
    def go(ox,oy):
        q=px
        for c,v in zip(s,ws):x.move_to(q+ox,py+oy);x.show_text(c);q+=v+jarak
    x.set_source_rgba(0,0,0,.6*a);[go(*o) for o in((0,2),(-2,0),(2,0),(0,-2))];x.set_source_rgba(*warna,a);go(0,0);return tw
def garis(x,p,q,warna,a,tebal=2,putus=None):
    x.new_path();x.set_dash(putus or []);x.set_line_width(tebal);x.set_source_rgba(*warna,a);x.move_to(p[0],p[1]);x.line_to(q[0],q[1]);x.stroke();x.set_dash([])
def titik(x,p,r,warna,a=1):x.new_path();x.arc(p[0],p[1],r,0,7);x.set_source_rgba(*warna,a);x.fill()
def penanda(x,p,warna,a,t,r=7,cincin=34):
    if a<=0:return
    titik(x,p,r,warna,a)
    for k in(0,1):
        f=(t*.7+k*.5)%1;x.new_path();x.set_line_width(2);x.set_source_rgba(*warna,a*(1-f)*.7);x.arc(p[0],p[1],r+f*cincin,0,7);x.stroke()
def label_besar(x,kecil,besar,warna,a,ukuran=64):   # satu pesan besar di bawah gambar
    if kecil:teks(x,kecil,510,1086,30,PUTIH,a,600,rata='c',jarak=4)
    teks(x,besar,510,1152,ukuran,warna,a,700,rata='c',jarak=1)
def label_sumber(x,s,s2=None):
    teks(x,s,510,1206 if s2 else 1212,23,ABU,.95,600,True,'c',1)
    if s2:teks(x,s2,510,1236,23,ABU,.95,600,True,'c',1)
class Episode:
    def __init__(s,folder):
        s.f=os.path.abspath(folder);s.n=json.load(open(s.f+'/naskah.json'));s.dur=s.n['durasi'];s.kata=json.load(open(s.f+'/kata.json'))
        s.frasa=[];i=0
        for a,ad in enumerate(s.n['adegan']):
            jml=sum(k[0]==a for k in s.kata);pot=ad.get('potong') or s._potong([k[1] for k in s.kata if k[0]==a])
            assert sum(pot)==jml,f'adegan {a+1}: potong {sum(pot)} kata, naskah {jml} kata'
            for q in pot:s.frasa.append(s.kata[i:i+q]);i+=q
        aw=[0]+[ceil((p[0][2]-.08)*FPS)/FPS for p in s.frasa[1:]];s.kf=[0]
        for q in aw:                       # keyframe di pergantian subtitle menyamarkan denyut kompresi
            if q-s.kf[-1]>1.6:s.kf.append(q)
        s.buf=np.zeros((H,W,4),np.uint8)
    @staticmethod
    def _potong(ws):                       # maks 4 kata / 24 huruf, putus di tanda baca
        o=[];n=0;l=0
        for w in ws:
            if n and(n>=4 or l+len(w)>24):o.append(n);n=l=0
            n+=1;l+=len(w)+1
            if w[-1] in '.?!,':o.append(n);n=l=0
        return o+([n] if n else [])
    def subtitle(s,x,t):
        for i,p in enumerate(s.frasa):
            t0=p[0][2]-.08 if i else -1;t1=min(s.frasa[i+1][0][2]-.08,p[-1][3]+.45) if i+1<len(s.frasa) else 1e9
            if not t0<=t<t1:continue
            x.select_font_face('barlow700');z=64;x.set_font_size(z);tw=x.text_extents(' '.join(w[1] for w in p))[4]
            if tw>900:z*=900/tw;x.set_font_size(z);tw=900
            X=540-tw/2;sp=x.text_extents('a b')[4]-x.text_extents('ab')[4];up=8*(1-muncul(t0,.18,t)) if i else 0;nx=[q for q in p if q[2]-.04<=t]
            for w in p:
                akt=bool(nx) and nx[-1] is w and t<w[3]+.15;x.set_source_rgba(0,0,0,.75)
                for o in((0,3),(-2,0),(2,0),(0,-2)):x.move_to(X+o[0],396+o[1]+up);x.show_text(w[1])
                x.set_source_rgba(*(EMAS if akt else PUTIH if t>=w[2]-.04 else(.64,.68,.72)),1);x.move_to(X,396+up);x.show_text(w[1]);X+=x.text_extents(w[1])[4]+sp
    def frame(s,ad,t):
        k=ad.kamera(t);v=np.ascontiguousarray(ad.partikel(t),'f4');assert v.shape[1]==8
        P=np.array([*k[0],*k[1],*k[2],*k[3],k[4],k[5],k[6],t,.5],'f4');_l.gambar(len(v),_p(v),_p(P),_p(s.buf))
        g=C.ImageSurface(C.FORMAT_RGB24,W,H,data=memoryview(s.buf.reshape(-1)),stride=W*4);x=C.Context(g);x.set_line_cap(C.LINE_CAP_ROUND)
        ad.hamparan(x,t,k);s.subtitle(x,t);g.flush();return s.buf
    def render(s,ad,a,b,keluar):
        kf=','.join(f'{q-a/FPS:.4f}' for q in s.kf if q>=a/FPS);tmp=keluar+'.tmp.mp4'
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','veryfast','-threads','1','-b:v','8.5M','-maxrate','12M','-bufsize','16M','-g','600','-sc_threshold','0','-force_key_frames',kf or '0','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',tmp],stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(s.frame(ad,i/FPS).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename(tmp,keluar)
