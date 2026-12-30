import sys,os
sys.path[:0]=['/home/claude/fin3','/home/claude/fin3/bh','/home/claude/fin3/ger'];os.chdir('/home/claude/fin3')
import importlib.util as u
q=u.spec_from_file_location('bmf','bm/film.py');g=u.module_from_spec(q);q.loader.exec_module(g)
from uji import bh
import numpy as np,cv2,math
from PIL import Image,ImageDraw
W,H,GOLD,WHITE,ORG,BIRU=g.W,g.H,g.GOLD,g.WHITE,g.ORG,g.BIRU;UN=(196,190,255);C=g.C if hasattr(g,'C') else None
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def sub(fr,s):
    im=g.spr(s,44,WHITE,bg=185);g.blit(fr,im,W//2,396,1)
FT=cv2.cvtColor(cv2.imread('bh/eht-m87.jpg'),cv2.COLOR_BGR2RGB)[:735]
def cincin(cx,cy,R,abu=0):              # foto EHT M87* (EHT Collaboration, CC BY 4.0), diperbesar
    k=R/84.3;o=cv2.warpAffine(FT,np.float32([[k,0,cx-639*k],[0,k,cy-341*k]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(10,4,2))
    if abu:
        g_=o.astype(np.float32).sum(2);g_=(g_-g_.min())/(g_.max()-g_.min());o=(np.repeat(g_[...,None],3,2)*255).astype(np.uint8)
    return o
def cap(fr,x,y,s='PENGGANTI SEMENTARA: NANTI FOTO EHT ASLI'):g.blit(fr,g.spr(s,24,(20,16,10),bg=0),x,y,1)
def stempel(fr,x,y,s="",*a):return
def _lama(fr,x,y,s='NANTI: FOTO EHT ASLI'):
    im=Image.fromarray(fr);d=ImageDraw.Draw(im);f=g.G.FM.P(26) if hasattr(g.G,'FM') else None
    w=int(f.getlength(s));d.rounded_rectangle([x-w/2-18,y-24,x+w/2+18,y+24],10,fill=(255,214,90));d.text((x,y),s,font=f,anchor='mm',fill=(30,20,5));fr[:]=np.array(im)
def kosong():
    fr=np.zeros((H,W,3),np.uint8);fr[:]=(7,8,20);g.bintang(fr,.5,1);return fr
def belah(judul,s,kub=1):
    a=bh(px=86,cx=540,cy=800,inc=.17,roll=-.25);b=cincin(540,800,250);fr=a.copy();fr[:,540:]=b[:,540:];g.line(fr,540,440,540,1190,WHITE,5)
    g.big(fr,judul,236,1,84 if len(judul)<16 else 66);sub(fr,s)
    if kub:g.tulis(fr,'GAYA FILM',270,1130,1,46,UN);g.tulis(fr,'FOTO ASLI',810,1130,1,46,WHITE)
    stempel(fr,715,800);g.src(fr,'KIRI: SIMULASI • KANAN: EHT COLLABORATION',1);return fr
P=[]
P.append(('1','0-6 dtk','Yang kiri black hole gaya film. Yang kanan foto asli. Kamu lebih merinding lihat yang mana?','Satu lingkaran dibelah dua, langsung terang sejak detik 0.',belah('KAMU TIM MANA?','Yang kiri black hole gaya film.')))
fr=bh(px=88,cy=800,roll=-.25,t=6);g.big(fr,'TIM FILM',236,1,112,UN);sub(fr,'Versi film memang megah.');g.src(fr,'SIMULASI • TIDAK BERSKALA',1);P.append(('2a','6-9 dtk','Versi film memang megah.','Belahan kiri melebar memenuhi layar, piringannya berputar.',fr))
fr=cincin(540,790,270);g.big(fr,'TIM FOTO ASLI',236,1,100,ORG);sub(fr,'black hole sungguhan,');g.tulis(fr,'55 JUTA TAHUN CAHAYA',540,1165,1,54);stempel(fr,540,790);g.src(fr,'GALAKSI M87 • FOTO: EHT COLLABORATION, 2019',1);P.append(('2b','9-15 dtk','Yang asli buram, tapi itu black hole sungguhan, lima puluh lima juta tahun cahaya dari sini.','Ganti ke foto asli, kamera pelan mendekat.',fr))
# 3 sinar
fr=kosong();cx,cy,s=560,800,62
for b in np.r_[np.arange(-7,-2.9,.5),np.arange(3,7.1,.5),[-2.62,2.62,-2.3,2.3,-1.5,1.5,-.7,.7]]:
    p=np.array([-9.5,b]);v=np.array([1.,0]);h2=(p[0]*v[1]-p[1]*v[0])**2;pts=[p.copy()]
    for i in range(3000):
        r=np.hypot(*p)
        if r<1 or abs(p[0])>9.6 or abs(p[1])>12:break
        dt=.02*r if r>2 else .012;v=v-1.5*h2*p/r**5*dt;p=p+v*dt;pts.append(p.copy())
    pt=((np.array(pts)*[s,-s]+[cx,cy])*8).astype(np.int32);jt=np.hypot(*p)<1.02;o=fr.copy();cv2.polylines(o,[pt],False,(255,196,96) if not jt else (150,80,70),5,cv2.LINE_AA,3);fr=cv2.addWeighted(o,.85,fr,.15,0)
fr[:450]=kosong()[:450];fr[1185:]=kosong()[1185:];cv2.circle(fr,(cx,cy),s,(0,0,0),-1,cv2.LINE_AA);cv2.circle(fr,(cx,cy),s,(255,225,170),3,cv2.LINE_AA)
g.big(fr,'CAHAYA DIBELOKKAN',236,1,84);sub(fr,'dibelokkan gravitasi.');g.src(fr,'SIMULASI • JALUR CAHAYA DIHITUNG',1);P.append(('3','15-20 dtk','Lingkaran terangnya muncul karena cahaya di dekat black hole dibelokkan gravitasi.','Sinar datang dari kiri satu per satu, membelok, sebagian tertelan.',fr))
fr=bh(px=88,cy=800,roll=-.25,t=9,dop=.8);g.big(fr,'YANG NGGAK ADA DI FILM',236,1,72,GOLD);sub(fr,'kelihatan lebih terang.');g.line(fr,250,1130,250,1000,GOLD,8);g.line(fr,250,1000,225,1032,GOLD,8);g.line(fr,250,1000,275,1032,GOLD,8);g.tulis(fr,'GAS MENDEKAT',290,1165,1,44,WHITE);g.src(fr,'SIMULASI • SUMBER: JAMES DKK. 2015',1);P.append(('4a','20-29 dtk','Nah, di film Interstellar, ada yang sengaja nggak ditampilkan. Gas yang bergerak ke arah kita harusnya kelihatan lebih terang.','Sisi kiri piringan pelan-pelan menyala. Ini kejutan utamanya.',fr))
fr=cincin(540,740,250);g.big(fr,'LIHAT BAGIAN BAWAH',236,1,82);sub(fr,'Bagian bawahnya lebih terang, kan?');g.ell(fr,540,955,265,105,WHITE,7,1);stempel(fr,540,740);g.tulis(fr,'LEBIH TERANG',540,1130,1,50,WHITE);g.src(fr,'FOTO: EHT COLLABORATION, 2019',1);P.append(('4b','29-33 dtk','Coba lihat foto aslinya. Bagian bawahnya lebih terang, kan?','Lingkaran penanda menuntun mata ke bagian bawah.',fr))
# 5a donat di Bulan
fr=kosong();g.halo(fr,400,900,230,.8);g.bola(fr,'bulan1',400,900,230)
g.line(fr,470,860,690,560,WHITE,4);g.line(fr,476,872,900,690,WHITE,4);cv2.circle(fr,(473,866),7,GOLD,-1,cv2.LINE_AA);cv2.circle(fr,(800,620),140,(24,28,52),-1,cv2.LINE_AA);cv2.circle(fr,(800,620),140,WHITE,5,cv2.LINE_AA)
cv2.circle(fr,(800,620),72,(214,150,84),46,cv2.LINE_AA);cv2.circle(fr,(800,618),72,(244,120,160),32,cv2.LINE_AA);rg=np.random.default_rng(2)
for i in range(26):
    a=rg.uniform(0,6.28);r=rg.uniform(62,83);b=rg.uniform(0,3.14);x,y=800+r*math.cos(a),618+r*math.sin(a);g.line(fr,x,y,x+9*math.cos(b),y+9*math.sin(b),[(255,240,120),(255,255,255),(120,220,255)][i%3],5)
g.big(fr,'KAYAK DONAT DI BULAN',236,1,70);sub(fr,'kayak lihat donat di Bulan.');g.tulis(fr,'±8 CM, DILIHAT DARI BUMI',560,1165,1,42);g.src(fr,'HITUNGAN: 42 MIKRODETIK BUSUR • ILUSTRASI',1);P.append(('5a','33-39 dtk','Terus kenapa buram? Dari Bumi kelihatannya kecil banget, kayak lihat donat di Bulan.','Dari foto, kamera mundur sampai cincinnya jadi titik di Bulan.',fr))
# 5b Bumi + teleskop
import glob
d=np.load([p for p in('/home/claude/alamilmu/panduan-render/kit/peta.npz','/home/claude/pos2/panduan-render/kit/peta.npz') if os.path.exists(p)][0]);la,lo,j=np.radians(d['la']),np.radians(d['lo']),d['jenis'];L0,B0,R=math.radians(-82),math.radians(-12),325
def pro(la,lo):
    x=np.cos(la)*np.sin(lo-L0);y=np.cos(B0)*np.sin(la)-np.sin(B0)*np.cos(la)*np.cos(lo-L0);z=np.sin(B0)*np.sin(la)+np.cos(B0)*np.cos(la)*np.cos(lo-L0);return x,y,z
print('jenis',[(k,round(float(np.degrees(la[j==k]).mean()),1),(j==k).sum()) for k in(0,1,2)])
fr=kosong();cx,cy=540,780;cv2.circle(fr,(cx,cy),R,(22,58,120),-1,cv2.LINE_AA);x,y,z=pro(la,lo);m=(z>0)&(j>0)
bm=np.zeros((H,W,3),np.uint8);X=(cx+R*x[m]).astype(int);Y=(cy-R*y[m]).astype(int);col=np.array([[88,140,96],[98,150,104],[98,150,104]],np.uint8)[j[m]];bm[Y,X]=col;bm=cv2.dilate(bm,np.ones((3,3),np.uint8));mk=bm.max(2)>0;fr[mk]=bm[mk]
sh=np.clip(1.15-((xx-cx+120)**2+(yy-cy+120)**2)/(R*1.35)**2*.6,.35,1.1);dk=np.hypot(xx-cx,yy-cy)<R;fr=np.where(dk[...,None],(fr*sh[...,None]).clip(0,255),fr).astype(np.uint8);cv2.circle(fr,(cx,cy),R,(140,190,255),4,cv2.LINE_AA)
T=[('CHILE 2',-23.0,-67.8),('SPANYOL',37.1,-3.4),('HAWAII 2',19.8,-155.5),('MEKSIKO',19.0,-97.3),('ARIZONA',32.7,-109.9),('KUTUB SELATAN',-89.9,-45)]
Q=[]
for n,a,b in T:
    x,y,z=pro(math.radians(a),math.radians(b));Q.append((cx+R*x,cy-R*y));print(n,round(z,2))
for i in range(6):
    for k in range(i):o=fr.copy();g.line(o,*Q[i],*Q[k],GOLD,3);fr=cv2.addWeighted(o,.6,fr,.4,0)
for (n,_,_),(x,y),(dx,dy) in zip(T,Q,((130,40),(-20,-52),(30,-48),(110,28),(20,-44),(0,48))):
    cv2.circle(fr,(int(x),int(y)),13,GOLD,-1,cv2.LINE_AA);cv2.circle(fr,(int(x),int(y)),13,(20,20,30),3,cv2.LINE_AA);g.tulis(fr,n,x+dx,y+dy,1,32)
g.big(fr,'8 TELESKOP JADI SATU',236,1,78);sub(fr,'harus kerja bareng');g.src(fr,'8 TELESKOP DI 6 TEMPAT • SUMBER: ESO, EHT',1);P.append(('5b','39-43 dtk','Delapan teleskop radio harus kerja bareng buat memotretnya.','Titik menyala satu per satu, lalu garis menyambungkannya.',fr))
a=cincin(540,790,250,1);b=cincin(540,790,250,0);k=np.clip((xx-540+(yy-790)*.25)/60+.5,0,1)[...,None];fr=(a*(1-k)+b*k).astype(np.uint8);g.big(fr,'WARNANYA TAMBAHAN',236,1,74);sub(fr,'Warna oranyenya tambahan,');stempel(fr,540,790);g.tulis(fr,'TANPA WARNA',270,1130,1,44);g.tulis(fr,'DIBERI WARNA',810,1130,1,44,WHITE);g.src(fr,'GELOMBANG RADIO 1,3 MM, TIDAK TERLIHAT MATA',1);P.append(('5c','43-49 dtk','Warna oranyenya tambahan, soalnya gelombang radio nggak kelihatan mata.','Warna menyapu dari kiri ke kanan, abu-abu jadi oranye.',fr))
P.append(('6','49-58 dtk','Fotonya keluar April dua ribu sembilan belas. Waktu pertama lihat, kamu kecewa atau merinding?','Kembali ke gambar awal, menyambung ke detik 0.',belah('KECEWA ATAU MERINDING?','kamu kecewa atau merinding?',0)))
for p in P:cv2.imwrite(f'bh/p{p[0]}.png',p[4][...,::-1])
# ---- lembar
from textwrap import wrap
FP=g.G.FM.P
import matplotlib.font_manager as _m
def lembar(I,nm,jd):
    cw,gp,mg=640,40,40;ph=int(cw*1130/1080);ch=ph+330;n=(len(I)+1)//2;S=Image.new('RGB',(mg*2+cw*2+gp,150+n*(ch+gp)),(244,243,238));d=ImageDraw.Draw(S);d.text((mg,70),jd,font=FP(44),anchor='lm',fill=(24,26,38))
    for i,(no,tm,na,gr,fr) in enumerate(I):
        x=mg+(i%2)*(cw+gp);y=130+(i//2)*(ch+gp);S.paste(Image.fromarray(cv2.resize(fr[140:1270],(cw,ph),interpolation=cv2.INTER_AREA)),(x,y))
        d.rounded_rectangle([x,y+ph+18,x+88,y+ph+66],12,fill=(24,26,38));d.text((x+44,y+ph+42),no,font=FP(30),anchor='mm',fill=(255,214,90));d.text((x+104,y+ph+42),tm,font=FP(28),anchor='lm',fill=(110,112,125));Y=y+ph+84
        for f,cl,s in((TX(28),(24,26,38),na),(TX(24),(150,84,20),'Gerak: '+gr)):
            ln='';out=[]
            for w in s.split():
                if f.getlength(ln+' '+w)>cw-6:out.append(ln);ln=w
                else:ln=(ln+' '+w).strip()
            out.append(ln)
            for l in out:d.text((x,Y),l,font=f,fill=cl);Y+=int(f.size*1.36)
            Y+=8
        assert Y<y+ch+20,(no,Y-y-ch)
    S.save(nm)
from PIL import ImageFont
_p=FP(28).path;_q=_p.replace('SemiBold','Medium').replace('Bold','Medium').replace('ExtraMedium','Medium');print(_p)
def TX(z):return ImageFont.truetype(_q if os.path.exists(_q) else _p,z)
lembar(P[:6],'bh/storyboard-black-hole-1.png','Storyboard: Film vs Foto Asli (1/2)');lembar(P[6:],'bh/storyboard-black-hole-2.png','Storyboard: Film vs Foto Asli (2/2)')
