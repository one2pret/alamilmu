"""Infografis bergerak untuk hamparan(x,t,k). Semua fungsi menerima t (detik video), jadi tinggal dipanggil tiap frame.
Lihat bentuknya di galeri.jpg (python3 galeri.py)."""
from mesin import *
def angka(n,d=0):                       # 828000 -> 828.000 ; 25.9 -> 25,9
    return f'{n:,.{d}f}'.replace(',','_').replace('.',',').replace('_','.')
def hitung(t,t0,t1,nilai,d=0,kira=True,bulat=1):
    """Teks angka yang naik dan BERHENTI tepat di t1. Tanda ± baru muncul saat berhenti."""
    f=ease(t0,t1,t);v=nilai*f
    return ('±' if kira else '')+angka(nilai,d) if f>=.999 else angka(round(v/bulat)*bulat if bulat>1 else v,d)
def panel(x,kx,ky,l,ti,a,gelap=.72,r=10):
    x.new_path();x.arc(kx+l-r,ky+r,r,-pi/2,0);x.arc(kx+l-r,ky+ti-r,r,0,pi/2);x.arc(kx+r,ky+ti-r,r,pi/2,pi);x.arc(kx+r,ky+r,r,pi,1.5*pi);x.close_path();x.set_source_rgba(.01,.02,.04,gelap*a);x.fill()
def teks_pelat(x,s,px,py,ukuran,warna,a=1,rata='c'):
    """Teks dengan pelat gelap. Pakai kalau label jatuh di atas area terang."""
    if a<=0:return
    x.select_font_face('barlow700');x.set_font_size(ukuran);w=sum(x.text_extents(c)[4] for c in s)+len(s)-1
    q=px-(w/2 if rata=='c' else w if rata=='r' else 0);panel(x,q-14,py-ukuran*.92,w+28,ukuran*1.25,a,.78);teks(x,s,q,py,ukuran,warna,a,700,jarak=1)
def isi(x,kx,ky,l,ti,warna,a):x.new_path();x.set_source_rgba(*warna,a);x.rectangle(kx,ky,l,ti);x.fill()
def batang_banding(x,t,baris,kotak=(100,900,860),selisih=None,nol='0',keluar=1e9,skala=None):
    """Batang perbandingan, SELALU mulai dari nol supaya jujur.
    baris: [(nama, nilai, teks nilai, warna, t_muncul, t_tumbuh, t_selesai), ...]
    selisih: (teks, t_muncul) menandai beda antara nilai terbesar dan terkecil."""
    kx,ky,l=kotak;n=len(baris);ti=34+90*n+(44 if selisih or nol else 0);a=muncul(min(b[4] for b in baris),.4,t)*(1-ease(keluar,keluar+.35,t))
    if a<=0:return
    panel(x,kx,ky,l,ti,a);x0=kx+30;P=l-300;m=skala or max(b[1] for b in baris)
    for i,(nm,v,s,w,tm,ta,tb) in enumerate(baris):
        g=a*muncul(tm,.35,t);y=ky+48+90*i
        isi(x,x0,y,P,30,(1,1,1),.10*g);isi(x,x0,y,P*v/m*ease(ta,tb,t),30,w,g)
        teks(x,nm,x0,y-9,26,PUTIH,g,600,jarak=2);teks(x,s,x0+P+20,y+29,46,w,g*muncul(tb-.25,.35,t),700)
    y1=ky+48+90*(n-1)+36;garis(x,(x0,ky+40),(x0,y1),ABU,.7*a);
    if nol:teks(x,nol,x0,y1+28,22,ABU,a,600,True)
    if selisih:
        g=a*muncul(selisih[1],.35,t);xa,xb=[x0+P*f(b[1] for b in baris)/m for f in(min,max)]
        for X in(xa,xb):garis(x,(X,ky+48),(X,y1+6),PUTIH,.8*g,2,[5,5])
        garis(x,(xa,y1+6),(xb,y1+6),PUTIH,g,2.5);teks(x,selisih[0],xb,y1+38,28,PUTIH,g,700,rata='r',jarak=1)
def batang_maju(x,f,y,a=1,warna=EMAS,kiri=None,kanan=None,tanda=(),x0=130,x1=890,tebal=16):
    """Progress bar. f 0..1. tanda: [(posisi 0..1, teks), ...] menyala saat dilewati."""
    if a<=0:return
    f=jepit(f);garis(x,(x0,y),(x1,y),(1,1,1),.14*a,tebal);X=x0+(x1-x0)*f
    if f>0:garis(x,(x0,y),(X,y),warna,a,tebal)
    titik(x,(X,y),tebal*1.5,warna,.25*a);titik(x,(X,y),tebal*.8,(1,.97,.88),a)
    for p,s in tanda:
        q=x0+(x1-x0)*p;on=jepit((f-p+.03)/.03);garis(x,(q,y+tebal),(q,y+tebal+12),PUTIH,a*(.35+.65*on));teks(x,s,q,y+tebal+42,25,PUTIH,a*(.4+.6*on),600,True,'c')
    if kiri:teks(x,kiri,x0,y-26,28,PUTIH,a,600,jarak=2)
    if kanan:teks(x,kanan,x1,y-26,36,warna,a,700,rata='r')
def cincin_maju(x,f,c,r,besar,kecil=None,warna=EMAS,a=1,tebal=20):
    """Bagian dari keseluruhan. Mulai dari jam 12, searah jarum jam."""
    if a<=0:return
    x.set_line_width(tebal);x.new_path();x.set_source_rgba(1,1,1,.12*a);x.arc(*c,r,0,2*pi);x.stroke()
    if f>0:x.new_path();x.set_source_rgba(*warna,a);x.arc(*c,r,-pi/2,-pi/2+2*pi*jepit(f));x.stroke()
    teks(x,besar,c[0],c[1]+r*.16,r*.5,warna,a,700,rata='c')
    if kecil:teks(x,kecil,c[0],c[1]+r*.45,max(22,r*.17),PUTIH,a,600,True,'c',1)
def garis_waktu(x,t,y,rentang,kejadian,a=1,x0=110,x1=910,kini=None,warna=EMAS):
    """Garis waktu berskala benar. kejadian: [(nilai, teks, warna, t_muncul), ...]; kini = nilai yang sedang dicapai."""
    if a<=0:return
    X=lambda v:x0+(x1-x0)*(v-rentang[0])/(rentang[1]-rentang[0]);garis(x,(x0,y),(x1,y),(1,1,1),.25*a,4)
    if kini is not None:garis(x,(x0,y),(X(kini),y),warna,a,6);titik(x,(X(kini),y),10,(1,.97,.88),a)
    for i,(v,s,w,tm) in enumerate(kejadian):
        g=a*muncul(tm,.35,t);s_=-1 if i%2==0 else 1;q=X(v);garis(x,(q,y),(q,y+s_*44*g),w,g,3);titik(x,(q,y),8,w,g)
        for j,b in enumerate(s.split('\n')):teks(x,b,min(max(q,150),870),y+(-56-28*(len(s.split(chr(10)))-1-j) if s_<0 else 74+28*j),26,w if j==0 else PUTIH,g,700 if j==0 else 600,rata='c')
def rasio_titik(x,t,penuh,total,kotak,t0,lama=1.2,warna=EMAS,kolom=10,a=1):
    """'3 dari 4' sebagai deretan titik. kotak=(x,y,lebar)."""
    s=kotak[2]/kolom
    for i in range(total):
        g=a*muncul(t0+lama*i/total,.25,t);q=(kotak[0]+(i%kolom+.5)*s,kotak[1]+(i//kolom+.5)*s);on=i<penuh;titik(x,q,s*.32*(.5+.5*g),warna if on else(1,1,1),g*(1 if on else .16))
def grafik_garis(x,X,Y,f,kotak,warna=EMAS,a=1,ymin=None,ymaks=None,teks_x=(),teks_y=()):
    """Grafik yang tergambar dari kiri. teks_x/teks_y: [(nilai, teks), ...]"""
    kx,ky,l,ti=kotak;ya=min(Y) if ymin is None else ymin;yb=max(Y) if ymaks is None else ymaks
    P=lambda u,v:(kx+l*(u-X[0])/(X[-1]-X[0]),ky+ti-ti*(v-ya)/(yb-ya))
    for v,s in teks_y:p=P(X[0],v);garis(x,p,(kx+l,p[1]),(1,1,1),.13*a,1.5);teks(x,s,kx-10,p[1]+8,22,ABU,a,600,True,'r')
    for u,s in teks_x:p=P(u,ya);teks(x,s,p[0],ky+ti+34,22,ABU,a,600,True,'c')
    U=np.linspace(X[0],X[0]+(X[-1]-X[0])*jepit(f),120);V=np.interp(U,X,Y);Q=[P(u,v) for u,v in zip(U,V)]
    if f>0:
        x.new_path();x.move_to(Q[0][0],ky+ti);[x.line_to(*q) for q in Q];x.line_to(Q[-1][0],ky+ti);x.close_path();x.set_source_rgba(*warna,.14*a);x.fill()
        x.new_path();x.move_to(*Q[0]);[x.line_to(*q) for q in Q[1:]];x.set_line_width(5);x.set_source_rgba(*warna,a);x.stroke();titik(x,Q[-1],9,(1,.97,.88),a)
def sebut(x,t,p,ujung,kecil,besar,warna,t0,t1,ukuran=46,kiri=False,t_besar=None):
    """Penanda di benda + garis penunjuk + label. p = hasil proyeksi()."""
    a=tampil(t0,t1,t)
    if a<=0 or not p[2]:return
    penanda(x,p,warna,a,t-t0);f=muncul(t0,.4,t);e=ujung;garis(x,p,(p[0]+(e[0]-p[0])*f,p[1]+(e[1]-p[1])*f),warna,.85*a)
    s=-1 if kiri else 1;g=muncul(t0+.2,.35,t)*a;garis(x,e,(e[0]+s*150*g,e[1]),warna,.85*g);r='r' if kiri else 'l'
    teks(x,kecil,e[0]+s*4,e[1]-12,29,PUTIH,g,600,rata=r,jarak=2)
    if besar:teks(x,besar,e[0]+s*4,e[1]+ukuran*.92,ukuran,warna,g*(muncul(t_besar,.3,t) if t_besar else 1),700,rata=r)
def penggaris(x,t,A,B,k,n,t0,t1,a=1,warna=EMAS,akhiran='×'):
    """Penggaris di dunia 3D dari A ke B dengan n tanda sama jarak, ikut kamera."""
    A,B=np.asarray(A,float),np.asarray(B,float);f=ease(t0,t1,t);p,e=proyeksi(A,k),proyeksi(A+(B-A)*f,k)
    if a<=0 or f<=0:return
    garis(x,p,e,warna,a,3);q=proyeksi(B,k);dx,dy=q[0]-p[0],q[1]-p[1];m=hypot(dx,dy)+1e-6;nx,ny=-dy/m,dx/m
    for i in range(1,n+1):
        g=a*jepit((f-i/n+.09)*12)
        if g>0:q=proyeksi(A+(B-A)*i/n,k);garis(x,(q[0]-nx*11,q[1]-ny*11),(q[0]+nx*11,q[1]+ny*11),warna,g,3);(teks_pelat if i==n else teks)(x,f'{i}{akhiran}',q[0]-nx*(46 if i==n else 32),q[1]-ny*(46 if i==n else 32)+10,38 if i==n else 30,warna if i==n else PUTIH,g,rata='c')
def panah(x,p,arah,L,warna,a=1,tebal=6):
    m=hypot(*arah)+1e-9;dx,dy=arah[0]/m,arah[1]/m;e=(p[0]+dx*L,p[1]+dy*L);garis(x,p,e,warna,a,tebal);h=tebal*3.2+4;th=atan2(dy,dx)+pi
    for s in(.5,-.5):garis(x,e,(e[0]+h*cos(th+s),e[1]+h*sin(th+s)),warna,a,tebal)
def arah_gerak(posisi,t,k,dt=.02):
    """Arah gerak di layar, DIHITUNG dari posisi(t). Jangan menebak arah panah."""
    p,q=proyeksi(posisi(t),k),proyeksi(posisi(t+dt),k);return q[0]-p[0],q[1]-p[1]
def jejak(x,posisi,t,k,lama,warna=EMAS,a=1,tebal=5,n=70):
    """Ekor memudar di belakang benda bergerak."""
    Q=[proyeksi(posisi(t-lama*(1-i/n)),k) for i in range(n+1)]
    for i,(p,q) in enumerate(zip(Q,Q[1:])):
        if p[2] and q[2]:garis(x,p,q,warna,a*(i+1)/n,tebal)
