"""Standar sampul Alam & Ilmu. Aturannya di ../SAMPUL.md
python3 sampul.py <folder>          -> <folder>/sampul.png + sampul-cek.jpg   (baca <folder>/sampul.json)
sampul.json: {"pola":"cerita"|"angka", "atas":[...], "bawah":[...], "detik":3.2, "geser":[0,0], "skala":1, "terang":1}
             "latar":"gambar.png" kalau latar bukan dari adegan.py (1080x1920, TANPA teks)
adegan.py boleh punya sampul_gambar(x,t,k): tanda, panah, atau siluet di atas simulasi."""
import sys,os,json,numpy as np,cairocffi as C
from math import *
W,H=1080,1920
PUTIH=(.97,.97,.95);KUNING=(1,.80,.22);HITAM=(0,0,.02)
GRID=(240,1680)        # yang tersisa di grid profil 3:4
AMAN=(70,1010,265,1562) # kiri, kanan, atas, bawah untuk teks. Di bawah 1562 tertutup jumlah tayangan
GAMBAR=(650,1240)      # ruang untuk gambar utama
LEBAR=930
# pola -> (garis dasar, ukuran maksimal, warna) tiap baris
POLA={'cerita':dict(atas=[(405,150,PUTIH),(605,196,KUNING)],bawah=[(1425,160,PUTIH),(1555,112,KUNING)]),
      'angka':dict(atas=[(385,122,PUTIH),(630,236,KUNING),(768,116,KUNING)],bawah=[(1545,112,PUTIH)])}
masalah=[]
def baris(x,s,y,ukuran,warna,cx=540,lebar=LEBAR,minimal=88):
    x.select_font_face('Anton');x.set_font_size(ukuran);e=x.text_extents(s)
    if e[2]>lebar:ukuran*=lebar/e[2];x.set_font_size(ukuran);e=x.text_extents(s)
    if ukuran<minimal:masalah.append(f'KATA TERLALU PANJANG: "{s}" jadi {ukuran:.0f} px, minimal {minimal}. Pendekkan.')
    X=cx-e[2]/2-e[0];x0,x1,y0=X+e[0],X+e[0]+e[2],y+e[1]
    if x0<AMAN[0]-1 or x1>AMAN[1]+1 or y0<AMAN[2] or y>AMAN[3]:masalah.append(f'KELUAR BATAS: "{s}" x={x0:.0f}-{x1:.0f} y={y0:.0f}-{y}')
    x.set_line_join(C.LINE_JOIN_ROUND);x.new_path();x.move_to(X,y);x.text_path(s)
    x.set_source_rgba(0,0,0,.55);x.set_line_width(26);x.stroke_preserve();x.set_source_rgba(0,0,0,.92);x.set_line_width(12);x.stroke()
    x.move_to(X,y);x.set_source_rgb(*warna);x.show_text(s)
def gelapkan(x):       # langit di belakang teks atas dan bawah
    for a,b,p,q in((0,300,.62,.62),(300,740,.62,0),(1230,1400,0,.6),(1400,1920,.6,.8)):
        g=C.LinearGradient(0,a,0,b);g.add_color_stop_rgba(0,*HITAM,p);g.add_color_stop_rgba(1,*HITAM,q);x.set_source(g);x.rectangle(0,a,W,b-a);x.fill()
def teks_sampul(x,pola,atas,bawah):
    P=POLA[pola];n=sum(len(s.split()) for s in atas+bawah)
    if n>8:masalah.append(f'TERLALU BANYAK KATA: {n}, maksimal 8')
    if len(atas)>len(P['atas']) or len(bawah)>len(P['bawah']):raise SystemExit(f'pola {pola}: maksimal {len(P["atas"])} baris atas, {len(P["bawah"])} baris bawah')
    b=P['bawah'] if len(bawah)>1 else [(1545,150,PUTIH)] if pola=='cerita' else P['bawah']
    for L,q in((atas,P['atas']),(bawah,b)):
        q=[list(r) for r in q[:len(L)]]
        x.select_font_face('Anton');x.set_font_size(100);muat=[min(1,LEBAR/x.text_extents(s.upper())[2]*100/r[1]) for s,r in zip(L,q)]
        if L is atas and len(q)>1:                      # baris yang mengecil dirapatkan supaya jaraknya tetap seragam
            for i in range(len(q)-1):q[i][0]+=.86*sum(r[1]*(1-f) for r,f in list(zip(q,muat))[i+1:])
        for s,(y,u,w) in zip(L,q):baris(x,s.upper(),y,u,w)
def tanda(x,p,r=44,warna=KUNING):      # titik yang dimaksud kata "di sini", "kamu", "Bumi"
    for rr,al in((80,.2),(48,.36),(30,.64)):
        g=C.RadialGradient(p[0],p[1],0,p[0],p[1],rr);g.add_color_stop_rgba(0,1,.8,.36,al);g.add_color_stop_rgba(1,1,.72,.25,0);x.set_source(g);x.new_path();x.arc(p[0],p[1],rr,0,7);x.fill()
    x.new_path();x.arc(p[0],p[1],21,0,7);x.set_source_rgba(0,0,0,.7);x.fill();x.new_path();x.arc(p[0],p[1],15,0,7);x.set_source_rgb(1,.95,.78);x.fill();x.new_path();x.arc(p[0],p[1],r,0,7);x.set_source_rgba(0,0,0,.8);x.set_line_width(20);x.stroke();x.new_path();x.arc(p[0],p[1],r,0,7);x.set_source_rgb(*warna);x.set_line_width(8);x.stroke()
def panah(x,a,k1,k2,b,warna=KUNING,tebal=12):   # lengkung dari kata ke benda: awal, dua titik kendali, ujung
    x.set_line_cap(C.LINE_CAP_ROUND);x.set_source_rgb(*warna);x.set_line_width(tebal);x.new_path();x.move_to(*a);x.curve_to(*k1,*k2,*b);x.stroke();q=atan2(b[1]-k2[1],b[0]-k2[0])
    for s in(1,-1):x.move_to(*b);x.line_to(b[0]+42*cos(q+pi+s*.55),b[1]+42*sin(q+pi+s*.55));x.stroke()
def siluet(x,gambar,rim=(1,.83,.42),dx=6,dy=-7):  # benda gelap dengan cahaya tepi. gambar(x) menggambar bentuknya
    for w,a,b in((rim,dx,dy),((.012,.016,.024),0,0)):x.save();x.translate(a,b);x.set_source_rgb(*w);gambar(x);x.restore()
def konteks(buf=None):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H) if buf is None else C.ImageSurface(C.FORMAT_RGB24,W,H,data=memoryview(buf.reshape(-1)),stride=W*4);x=C.Context(s);x.set_line_cap(C.LINE_CAP_ROUND);return s,x
def simpan(s,png):
    """Simpan + lembar cek: penuh dengan batas, potongan 3:4, potongan kotak, dan ukuran kecil di grid."""
    import cv2
    s.flush();s.write_to_png(png);I=cv2.imread(png);K=I.copy()
    cv2.rectangle(K,(3,GRID[0]),(W-4,GRID[1]),(60,220,60),5);cv2.rectangle(K,(AMAN[0],AMAN[2]),(AMAN[1],AMAN[3]),(60,60,255),4);cv2.rectangle(K,(0,1572),(390,1680),(200,120,40),4)
    O=np.full((960,1500,3),24,np.uint8);O[:,:540]=cv2.resize(K,(540,960),interpolation=cv2.INTER_AREA)
    G=I[GRID[0]:GRID[1]];O[20:740,560:1100]=cv2.resize(G,(540,720),interpolation=cv2.INTER_AREA)
    for j,(w,h) in enumerate(((165,220),(120,160),(90,120))):O[20+250*j:20+250*j+h,1130:1130+w]=cv2.resize(G,(w,h),interpolation=cv2.INTER_AREA)
    cv2.imwrite(png[:-4]+'-cek.jpg',O,[1,92]);t=cv2.cvtColor(I[GAMBAR[0]:GAMBAR[1]],cv2.COLOR_BGR2GRAY).mean()
    if t<14:masalah.append(f'GAMBAR TERLALU GELAP: rata-rata {t:.0f}, minimal 14')
    for q in masalah:print('PERBAIKI  '+q)
    print(png,'| OK' if not masalah else '| BELUM LULUS','| sekarang buka',os.path.basename(png[:-4])+'-cek.jpg');return not masalah
if __name__=='__main__':
    F=os.path.abspath(sys.argv[1]);J=json.load(open(F+'/sampul.json'));ad=k=None;t=J.get('detik',0)
    if 'latar' in J:
        import cv2
        I=cv2.imread(os.path.join(F,J['latar']));assert I is not None and I.shape[:2]==(H,W),'latar harus 1080x1920';buf=np.ascontiguousarray(cv2.cvtColor(I,cv2.COLOR_BGR2BGRA))
    else:
        import mesin as m,importlib.util
        q=importlib.util.spec_from_file_location('adegan',F+'/adegan.py');ad=importlib.util.module_from_spec(q);q.loader.exec_module(ad)
        k=list(ad.kamera(t));k[4]*=J.get('skala',1);g=J.get('geser',[0,0]);k[5]+=g[0];k[6]+=g[1];ad.kamera=lambda _:tuple(k)
        buf=np.zeros((H,W,4),np.uint8);v=np.ascontiguousarray(ad.partikel(t),'f4')          # hanya partikel: tanpa subtitle dan label, tanpa kata.json
        P=np.array([*k[0],*k[1],*k[2],*k[3],k[4],k[5],k[6],t,.5],'f4');m._l.gambar(len(v),m._p(v),m._p(P),m._p(buf))
    if J.get('terang',1)!=1:                 # skala besar menyebar partikel jadi redup: naikkan 1.2-2
        import cv2
        buf=np.ascontiguousarray(cv2.convertScaleAbs(buf,alpha=J['terang']))
    s,x=konteks(buf);gelapkan(x)
    if ad is not None and hasattr(ad,'sampul_gambar'):ad.sampul_gambar(x,t,tuple(k))
    teks_sampul(x,J['pola'],J['atas'],J.get('bawah',[]));sys.exit(0 if simpan(s,F+'/sampul.png') else 1)
