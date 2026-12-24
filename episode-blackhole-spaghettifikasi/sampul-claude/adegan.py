"""Sampul lubang hitam versi Claude. python3 ../../panduan-render/kit/sampul.py .
Cakram dibelokkan dengan persamaan lensa gravitasi (hampiran), bayangan 2,6 jari-jari Schwarzschild, sisi yang mendekat lebih terang.
Kaki paling dekat ke lubang dan paling meregang, sesuai naskah."""
from mesin import *
PUSAT=(715,1172);RS=60                       # piksel per jari-jari Schwarzschild
def kamera(t):return buat_kamera(0,0,RS,*PUSAT)
def partikel(t):
    d,r,u=kamera(t)[:3];g=np.random.default_rng(11);N=900000;miring=radians(13);roll=radians(-10)
    R=3+8.5*g.random(N)**1.7;A=g.random(N)*2*pi;X=R*np.cos(A);Y=R*np.sin(A)          # Y>0: di belakang lubang
    pita=.45+.55*np.sin(R*5.2+.8*np.sin(3*A))**2;v=np.sqrt(.5/R);dop=(1/(1+v*np.cos(A)*cos(miring)))**3   # kiri mendekat
    I=(3/R)**2.1*np.clip((R-3)*3,0,1)*np.clip((11.5-R)/3,0,1)*pita*dop*(.4+.9*g.random(N))
    bx=X;by=Y*sin(miring)+g.normal(0,.035,N)*R/3;b=np.hypot(bx,by)+1e-6;tE=2*np.clip(Y*cos(miring),0,None);ak=np.sqrt(b*b+4*tE)
    o=[]
    for tanda,m in((1,1.),(-1,.35)):                                             # bayangan pertama dan kedua dari lensa
        q=(b+tanda*ak)/2;aq=abs(q);ok=((Y<=0)&(tanda>0))|((Y>0)&(aq>2.62));x=bx/b*q;y=by/b*q;x,y=x*cos(roll)-y*sin(roll),x*sin(roll)+y*cos(roll)
        h=np.clip(I/1.6,0,1);w=np.column_stack([np.ones(N),.50+.42*h,.16+.62*h]);P=x[:,None]*r+y[:,None]*u
        o.append(np.column_stack([P,w,.21*m*I,np.full(N,.8)])[ok])
    n=5000;a=g.random(n)*2*pi;q=2.62+abs(g.normal(0,.03,n));o.append(np.column_stack([(q*np.cos(a))[:,None]*r+(q*np.sin(a))[:,None]*u,np.tile([1,.9,.7],(n,1)),np.full(n,.35),np.full(n,.8)]))
    n=1600;o.append(np.column_stack([g.uniform(-16,9,n)[:,None]*r+g.uniform(-16,24,n)[:,None]*u,np.tile([.8,.87,1],(n,1)),.5*g.random(n)**5,np.full(n,.9)]))
    return np.vstack(o)
def _kurva(s):                               # garis tengah tubuh: kepala kiri atas -> kaki di tepi lubang
    a,b,c,e=[np.array(q,float) for q in((225,832),(345,905),(490,985),(626,1092))];s=np.asarray(s)[...,None]
    p=(1-s)**3*a+3*(1-s)**2*s*b+3*(1-s)*s*s*c+s**3*e;v=3*(1-s)**2*(b-a)+6*(1-s)*s*(c-b)+3*s*s*(e-c);v/=np.linalg.norm(v,axis=-1,keepdims=True);return p,np.stack([-v[...,1],v[...,0]],-1),v
def _pita(x,s0,s1,tengah,lebar):             # bentuk di sepanjang tubuh: pergeseran samping dan setengah lebar (fungsi s)
    s=np.linspace(s0,s1,60);p,n,_=_kurva(s);m=np.array([tengah(q) for q in s])[:,None];w=np.array([lebar(q) for q in s])[:,None]
    for i,q in enumerate(np.vstack([p+n*(m+w),(p+n*(m-w))[::-1]])):(x.line_to if i else x.move_to)(*q)
    x.close_path()
def _bagian():                               # tiap bagian digambar sendiri supaya sambungannya tidak berlubang
    p,n,v=_kurva(np.array(0.));K=lambda a,b:tuple(p+a*n+b*v);B=[]
    B.append(lambda x:x.arc(*p,60,0,7))
    B.append(lambda x:_pita(x,.085,.43,lambda s:0,lambda s:18+50*sin(pi*min(1,(s-.085)/.1)/2)-32*jepit((s-.18)/.2)))   # leher, bahu, badan
    for k in(1,-1):
        B.append(lambda x,k=k:_pita(x,.40,1,lambda s:k*(19+9*jepit((s-.4)/.15)-20*jepit((s-.55)/.45))+9*jepit((s-.5)/.15)*(1-jepit((s-.9)/.1))*sin(34*s+1.2*k),lambda s:16-10*jepit((s-.4)/.6)))   # kaki meregang seperti mi
        a=[K(k*50,100),K(k*116,68),K(k*142,-26)]
        def lengan(x,a=a):
            x.move_to(*a[0]);x.line_to(*a[1]);x.line_to(*a[2])
        lengan.garis=34;B.append(lengan)
    return B
def _gambar(x,warna,tambah):
    x.set_source(warna) if not isinstance(warna,tuple) else x.set_source_rgb(*warna)
    for b in _bagian():
        x.new_path();b(x);g=getattr(b,'garis',0)
        if g:x.set_line_width(g+tambah);x.stroke()
        else:
            if tambah:x.set_line_width(tambah);x.stroke_preserve()
            x.fill()
def sampul_gambar(x,t,k):
    import cairocffi as C
    x.set_line_join(C.LINE_JOIN_ROUND);x.set_line_cap(C.LINE_CAP_ROUND);_gambar(x,(.01,.01,.02),22)
    g=C.LinearGradient(200,800,618,1100);[g.add_color_stop_rgb(f,*w) for f,w in((0,(1,.98,.92)),(.42,(1,.93,.74)),(.75,(1,.72,.28)),(1,(1,.42,.12)))];_gambar(x,g,0)
