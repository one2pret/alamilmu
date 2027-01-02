"""python3 ph/video.py cek <detik...> | render <awal> <akhir> <berkas>"""
import sys,os,json,subprocess,importlib.util as iz
D_=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));z=iz.spec_from_file_location('phf',D_+'/ph/film.py');F=iz.module_from_spec(z);z.loader.exec_module(F);globals().update({k:v for k,v in vars(F).items() if k[:2]!='__' and k!='z'})
Image=g.Image;win=g.win;ND=62.8;KG=json.load(open('ph/kata.json'))
PAKSA={('dekat-dekatnya',2),('bisa',6),('seratus',12),('tujuh',13),('waktu',16),('sekarang',21),('hujannya',28),('dan',30),('langsung',32),('bagian',36),('lagi',37),('termasuk',39),('tapi',45),('hari',49),('sekitar',51),('kotamu',55)}|{('dalam',6),('jemuran',42)}
ch=[];cur=[]
_f=__import__('PIL.ImageFont',fromlist=['x']).truetype('/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf',42);LB_=lambda c:_f.getlength(' '.join(q[1] for q in c))
def fl():
    global cur
    if cur:ch.append((cur[0][2],cur[-1][3],' '.join(q[1] for q in cur),[q[2] for q in cur],0));cur=[]
for q in KG:
    if cur and ((q[1],int(q[2])) in PAKSA or cur[0][0]!=q[0] or cur[-1][1][-1] in '.?' or (cur[-1][1][-1]==',' and len(cur)>1 and q[1]!='iya,') or LB_(cur+[q])>880):fl()
    cur.append(q)
fl();G.CHG[:]=ch
if sys.argv[1:2]==['teks']:print('\n'.join(f'{c[0]:6.2f} {c[2]}' for c in ch));sys.exit()
def J(fr,t,s,a,b,z_=92,c=WHITE):v=win(t,a,b,.22);v>.01 and g.big(fr,s,236-14*(1-e((t-a)/.25)),v,z_,c)
def S(fr,t,s,a,b):v=win(t,a,b,.3);v>.01 and g.src(fr,s,v)
def a1(t):
    fr=s1(t,e((t-4.9)/.4)*(1-e((t-9.2)/.3)))
    return fr
def a2(t):return s2(t,e((t-15.3)/2.0),(e((t-11.7)/.35),e((t-16.95)/.35)))
def a3(t):return s3(t-20)
def a4(t):return s8(t-25,1-e((t-28.98)/1.3),1-e((t-30.1)/1.5),e((t-31.75)/.9))
def a5(t):return s4(t-34,(e((t-37.0)/.4),e((t-37.9)/.4)),e((t-34.7)/1.3),e((t-39.2)/.35))
def a6(t):return s5(t-40.7,e((t-42.2)/2.4))
def a7(t):
    fr=s2(t,-.42*(1-e((t-48.3)/2.0)),(0,0));p=posisi(0);v=e((t-48.9)/.4)
    if v>.01:
        k=(t*.8)%1;g.ell(fr,p[0],p[1],38+46*k,38+46*k,GOLD,5,v*(1-k));o=fr.copy();g.line(o,OX-OR*EK-80,OY,p[0]+34,p[1],GOLD,6);cv2.addWeighted(o,v,fr,1-v,0,fr);g.ell(fr,p[0],p[1],38,38,GOLD,5,v)
    w=e((t-49.65)/.3)
    if w>.01:
        o=fr.copy();cv2.rectangle(o,(150,996),(930,1192),(18,24,48),-1);cv2.rectangle(o,(150,996),(930,1005),GOLD,-1);cv2.addWeighted(o,w*.95,fr,1-w*.95,0,fr);g.tulis(fr,'MINGGU, 3 JANUARI',540,1046,w,52,WHITE);g.tulis(fr,'09.33 WIB',540,1126,e((t-51.7)/.3),84,GOLD)
    return fr
def a8(t):return s6(t-54,(e((t-56.0)/.2),e((t-57.2)/.2)))
@lru_cache(None)
def TERIK():return g.gr([(0,(214,84,30)),(520,(246,140,50)),(1200,(255,206,110)),(H,(250,190,96))]).clip(0,255).astype(np.uint8)
def a9(t):          # adu kota: pertanyaan, bukan klaim
    fr=TERIK().copy();lukis(fr,lambda x:surya(x,540,560,96,t))
    fr[1400:]=TERIK()[1400:]
    for k,(s,c) in enumerate((('SURABAYA?',WHITE),('BEKASI?',WHITE),('SEMARANG?',WHITE),('KOTAMU?',GOLD))):
        a=58.55+k*.55;v=e((t-a)/.16)
        if v>.01:
            y=790+k*112;q=1+.25*(1-e((t-a)/.22));w_=int(330*q);o=fr.copy();cv2.rectangle(o,(540-w_,int(y-46*q)),(540+w_,int(y+46*q)),(40,16,10),-1);cv2.rectangle(o,(540-w_,int(y-46*q)),(540-w_+12,int(y+46*q)),c,-1);cv2.addWeighted(o,.86*v,fr,1-.86*v,0,fr);g.tulis(fr,s,540,y,v,62,c)
    return fr
AD=[(0,a1),(11.25,a2),(20.45,a3),(25.0,a4),(34.2,a5),(40.7,a6),(47.5,a7),(54.35,a8),(58.05,a9),(ND-.45,lambda t:s1(t-ND,0))]
def frame(t):
    i=max(j for j,(a,_) in enumerate(AD) if t>=a);fr=AD[i][1](t);d=.3 if i<9 else .45
    if i and t<AD[i][0]+d:fr=g.mix(AD[i-1][1](t),fr,e((t-AD[i][0])/d))
    fr=np.ascontiguousarray(fr)
    J(fr,t,'KOTAMU LAGI TERIK?',-1,3.0,84);J(fr,t,'MATAHARI LAGI DEKAT',3.15,4.75,80,GOLD);J(fr,t,'BUKA BAJU?',4.9,6.3,112)
    for k,(a,s) in enumerate(((6.42,'GOSONG DALAM 3 DETIK'),(7.1,'GOSONG DALAM 2 DETIK'),(7.78,'GOSONG DALAM 1 DETIK'))):J(fr,t,s,a,a+.62 if k<2 else 9.15,76,MR)
    J(fr,t,'NGGAK!',9.37,11.3,150,HJ);J(fr,t,'147 JUTA KM',11.95,15.2,120,GOLD);J(fr,t,'BEDANYA CUMA ±3%',18.0,20.4,86,GOLD)
    J(fr,t,'EROPA LAGI DINGIN',20.95,24.8);J(fr,t,'KENAPA PANAS?',25.4,28.7,100);J(fr,t,'AWANNYA SEDIKIT',28.95,34.1,90,GOLD)
    J(fr,t,'BUMI JUGA MIRING',34.6,40.5,92,GOLD);J(fr,t,'JANGAN KELAMAAN',41.5,45.45,90);J(fr,t,'BUKAN SALAH JARAKNYA',45.66,47.5,70,GOLD)
    J(fr,t,'PALING DEKAT KAPAN?',48.5,54.3,78);J(fr,t,'KOTAMU GIMANA?',54.7,57.95,100);J(fr,t,'KOTA PALING PANAS?',58.25,ND-.5,82)
    for s,a,b in(('ILUSTRASI • TIDAK BERSKALA',0,11.1),('BENTUK ORBIT SESUAI ASLI • UKURAN BENDA TIDAK BERSKALA',11.6,20.3),('ILUSTRASI',20.8,24.8),('ILUSTRASI • SUMBER PENJELASAN: BMKG',25.3,34.0),('ILUSTRASI • TIDAK BERSKALA • SUMBER: NASA',34.5,40.5),('ILUSTRASI',41,47.3),('SUMBER: US NAVAL OBSERVATORY, BMKG',48,54.2)):S(fr,t,s,a if a else -1,b)
    if t<ND-.5:g.G.sub(fr,t)
    return fr
if __name__=='__main__':
    if sys.argv[1]=='cek':
        im=[cv2.resize(frame(float(v))[130:1280],(270,288),interpolation=cv2.INTER_AREA) for v in sys.argv[2:]];im+=[im[0]*0]*(-len(im)%7)
        Image.fromarray(np.vstack([np.hstack(im[i:i+7]) for i in range(0,len(im),7)])).save('ph/cek.png')
    else:
        a,b=int(sys.argv[2]),int(sys.argv[3]);p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','60','-i','-','-c:v','libx264','-preset','veryfast','-crf','17','-threads','1','-pix_fmt','yuv420p',sys.argv[4]],stdin=subprocess.PIPE)
        for n in range(a,b):p.stdin.write(frame(n/60).tobytes())
        p.stdin.close();p.wait()
