import sys,os
os.chdir('/home/claude/fin3');import importlib.util as u
q=u.spec_from_file_location('bhf','bh/film.py');F=u.module_from_spec(q);q.loader.exec_module(F)
g=F.g;G=g.G;np,cv2,math,W,H,GOLD,WHITE,ORG=F.np,F.cv2,F.math,F.W,F.H,F.GOLD,F.WHITE,F.ORG
from PIL import Image,ImageDraw,ImageFont
BIRU=(150,205,255);UN=F.UN
def sub(fr,s):g.blit(fr,g.spr(s,44,WHITE,bg=185),540,396,1)
def bumi(fr,x,y,r,a=1):g.titik(fr,x,y,(90,150,255),r/26,.5,0);g.bola(fr,'bumi',x,y,r,a)
def orbit(fr,cx,cy,a,b,th,n=70,sp=1.9):
    P=lambda t:(cx+a*math.cos(t),cy+b*math.sin(t));pt=np.int32([[8*c for c in P(i/90*math.pi)] for i in range(181)]);o=fr.copy();cv2.polylines(o,[pt],False,(120,140,190),3,cv2.LINE_AA,3);fr[:]=cv2.addWeighted(o,.55,fr,.45,0)
    for i in range(n):
        k=1-i/n;x,y=P(th-i/n*sp);o=fr.copy() if i%10==0 else o;cv2.circle(fr,(int(x),int(y)),int(1+6*k),tuple(int(40+c*k*.75) for c in(90,150,230)),-1,cv2.LINE_AA)
    return P(th)
P=[]
def add(*a):P.append(a)
# 1a
fr=G.matahari2(10,540,760,300,1);x,y=orbit(fr,540,760,475,170,.75);bumi(fr,x,y,46);g.big(fr,'BUMI KESEDOT NGGAK?',236,1,80);sub(fr,'Kalau Matahari tiba-tiba');g.src(fr,'ILUSTRASI • TIDAK BERSKALA',1)
add('1a','0-3 dtk','Kalau Matahari tiba-tiba...','Matahari menyala terang, Bumi kecil mengelilinginya.',fr)
fr=F.lubang(8,0,.62,760);_y,_x=np.mgrid[0:H,0:W].astype(np.float32);_k=1-F.g.np.clip((np.hypot((_x-540)/330,(_y-760)/360)-.62)/.36,0,1)**1.3;fr=np.maximum((fr*_k[...,None]).astype(np.uint8),F.ruang(8));x,y=orbit(fr,540,760,475,170,.75);bumi(fr,x,y,46);g.big(fr,'TEBAK DULU!',236,1,104,GOLD);sub(fr,'Bumi bakal kesedot nggak?');g.src(fr,'SIMULASI • BLACK HOLE DIPERBESAR',1)
add('1b','3-7 dtk','...diganti black hole yang beratnya sama, Bumi bakal kesedot nggak? Tebak dulu.','Matahari padam sekejap, lalu black hole muncul di tempat yang sama.',fr)
# 2
fr=F.ruang(3)
S=G.matahari2(10,540,790,360,1);yy,xx=np.mgrid[0:H,0:W].astype(np.float32);d=np.hypot(xx-540,yy-790)
S=S.astype(np.float32);m=np.clip((430-d)/60,0,1)[...,None];fr=(fr*(1-m*.42)+S*m*.42).astype(np.uint8)
for r,a in((280,.55),(200,.65),(130,.8)):
    k=G.matahari2(10,540,790,r,.0);m=np.clip(r+.5-d,0,1)[...,None]*a;fr=(fr*(1-m)+k*m).astype(np.uint8);cv2.circle(fr,(540,790),r,(255,220,150),2,cv2.LINE_AA)
cv2.circle(fr,(540,790),9,(0,0,0),-1,cv2.LINE_AA);cv2.circle(fr,(540,790),12,WHITE,3,cv2.LINE_AA)
for a in(.32,2.82,3.46,5.96):
    c,s=math.cos(a),math.sin(a)
    for w,cl in((14,(0,0,0)),(7,WHITE)):
        g.line(fr,540+395*c,790+395*s,540+300*c,790+300*s,cl,w);
        for e_ in(-1,1):g.line(fr,540+300*c,790+300*s,540+328*c-e_*20*s,790+328*s+e_*20*c,cl,w)
g.big(fr,'DIPENCET JADI 6 KM',236,1,84);sub(fr,'tinggal enam kilometer.');g.tulis(fr,'BERATNYA TETAP SAMA',540,1165,1,48,GOLD);g.src(fr,'HITUNGAN: 4GM/c² = 5,9 KM • TITIK DIPERBESAR',1)
add('2','8-20 dtk','Black hole itu apa sih? Bayangin Matahari dipencet terus sampai lebarnya tinggal enam kilometer. Beratnya tetap sama, cuma jadi padat banget.','Matahari menciut bertahap sampai jadi titik hitam. Angka kilometernya turun cepat.',fr)
# 3 senter diarahkan ke black hole
fr=F.ruang(5);cx,cy,s=690,790,96;o=np.zeros_like(fr);r0=5.35;uj=[]
for dg in(-46,-39,-33,-28.5,-23,-17,-11,-5.5,0,5.5,11,17,23,28.5,33,39,46):
    al=math.radians(dg);p=np.array([-r0,0.]);v=np.array([math.cos(al),math.sin(al)]);v=v/math.sqrt(1-math.sin(al)**2/r0);h2=(p[0]*v[1]-p[1]*v[0])**2;pt=[p.copy()]
    for k in range(6000):
        r=np.hypot(*p)
        if r<1.0 or r>6.4:break
        d_=.004*max(r,1);v=v-1.5*h2*p/r**5*d_;p=p+v*d_;pt.append(p.copy())
    q=np.array(pt)*s+[cx,cy];jt=np.hypot(*p)<1.05;cv2.polylines(o,[(q*8).astype(np.int32)],False,(232,84,66) if jt else (255,205,110),6,cv2.LINE_AA,3)
fr[446:1125]=cv2.add(fr[446:1125],o[446:1125]);cv2.circle(fr,(cx,cy),s,(0,0,0),-1,cv2.LINE_AA);cv2.circle(fr,(cx,cy),s,(255,255,255),4,cv2.LINE_AA)
X=int(cx-r0*s);cv2.rectangle(fr,(X-135,cy-22),(X-38,cy+22),(86,98,130),-1,cv2.LINE_AA);cv2.fillPoly(fr,[np.int32([[X-40,cy-24],[X,cy-42],[X,cy+42],[X-40,cy+24]])],(150,164,200),cv2.LINE_AA);g.titik(fr,X+4,cy,(255,235,190),1.1,1,0)
g.tulis(fr,'SENTER',118,cy+85,1,34)
g.big(fr,'CAHAYA PUN KETARIK',236,1,82);sub(fr,'cahaya pun nggak bisa keluar lagi.');g.tulis(fr,'JAUH: LOLOS',330,1165,1,40,GOLD);g.tulis(fr,'DEKAT: KETELAN',760,1165,1,40,(255,140,120));g.src(fr,'SIMULASI • JALUR CAHAYA DIHITUNG',1)
add('3','21-28 dtk','Saking padatnya, kalau sudah terlalu dekat, cahaya pun nggak bisa keluar lagi. Makanya kelihatan hitam.','Senter menyala ke arah black hole. Cahaya yang jauh lolos, yang terlalu dekat ketelan.',fr)
# 4
fr=F.ruang(7);x,y=orbit(fr,540,790,450,300,-.6,110,4.4);cv2.circle(fr,(540,790),13,(0,0,0),-1,cv2.LINE_AA);g.titik(fr,540,790,UN,.9,.8,0);cv2.circle(fr,(540,790),11,(0,0,0),-1,cv2.LINE_AA);cv2.circle(fr,(540,790),14,UN,4,cv2.LINE_AA);bumi(fr,x,y,64)
g.tulis(fr,'BLACK HOLE',540,848,1,34,UN);g.big(fr,'NGGAK KESEDOT!',236,1,100,(150,235,170));sub(fr,'jadi tarikannya nggak berubah.');g.tulis(fr,'BERAT SAMA, JARAK SAMA',540,1165,1,46);g.src(fr,'ILUSTRASI • TIDAK BERSKALA • SUMBER: NASA',1)
add('4','29-41 dtk','Nah, Bumi gimana? Ternyata nggak kesedot. Beratnya sama, jaraknya juga sama, jadi tarikannya nggak berubah. Bumi tetap muter kayak biasa.','Jawaban baru muncul di sini. Bumi terus berputar, jejak birunya menyambung.',fr)
# 5a siang -> gelap
si=g.gr([(0,(70,150,226)),(900,(140,200,240)),(1500,(236,232,206)),(H,(236,232,206))]).clip(0,255).astype(np.uint8);g.titik(si,300,640,(255,240,200),3.2,1,0);cv2.circle(si,(300,640),62,(255,252,232),-1,cv2.LINE_AA)
ma=g.gr([(0,(4,6,16)),(900,(8,12,30)),(1500,(20,24,48)),(H,(20,24,48))]).clip(0,255).astype(np.uint8);g.bintang(ma,1.,4)
def kota(fr,mal):
    r_=np.random.default_rng(8);x=-20
    while x<W:
        w=int(r_.integers(80,150));h=int(r_.integers(180,520));cv2.rectangle(fr,(x,1290-h),(x+w,1920),(16,20,38) if mal else (70,92,128),-1)
        for i in range(x+16,x+w-20,30):
            for j in range(1290-h+22,1240,42):
                on=r_.random()<.45;cv2.rectangle(fr,(i,j),(i+14,j+20),((255,206,120) if on else (30,36,60)) if mal else (150,176,206),-1)
        x+=w+int(r_.integers(4,16))
kota(si,0);kota(ma,1);fr=F.belah(si,ma,540);g.big(fr,'8 MENIT KEMUDIAN',236,1,92);sub(fr,'siang langsung jadi gelap.');g.src(fr,'ILUSTRASI • CAHAYA MATAHARI PERLU ±8,3 MENIT KE BUMI',1)
add('5a','42-47 dtk','Tapi sekitar delapan menit kemudian, siang langsung jadi gelap.','Garis gelap menyapu kota dari kanan ke kiri. Lampu gedung menyala.',fr)
# 5b beku
fr=F.ruang(9);bumi(fr,540,790,300);b=fr.astype(np.float32);d=np.hypot(xx-540,yy-790);m=np.clip(300.5-d,0,1)[...,None];l=b.mean(2,keepdims=True);n=cv2.resize(np.random.default_rng(3).random((40,40)).astype(np.float32),(H,H),interpolation=cv2.INTER_CUBIC)[:,:W,None]
n=.55*n+.45*cv2.resize(np.random.default_rng(5).random((150,150)).astype(np.float32),(H,H),interpolation=cv2.INTER_CUBIC)[:,:W,None]
z=np.clip(1-(((xx-540)*.55+(yy-790)*.75)/300+.25),.25,1)[...,None];es=np.array([206,230,250])*(.38+.62*z)*(.82+.25*n)+l*.12;k=np.clip((-(yy-790)/300+.55+.9*(n[...,0]-.5))*5,0,1)[...,None]*.55+.4;fr=(b*(1-m*k)+es*m*k).clip(0,255).astype(np.uint8);cv2.circle(fr,(540,790),300,(190,225,255),4,cv2.LINE_AA)
g.big(fr,'BUMI MEMBEKU',236,1,108,BIRU);sub(fr,'Habis itu Bumi pelan-pelan membeku.');g.src(fr,'ILUSTRASI',1)
add('5b','47-51 dtk','Habis itu Bumi pelan-pelan membeku.','Es menjalar dari kutub sampai menutupi Bumi.',fr)
# 6
fr=G.matahari2(13,540,760,300,1);x,y=orbit(fr,540,760,475,170,2.4);bumi(fr,x,y,46);g.big(fr,'TIM MANA TADI?',236,1,100);sub(fr,'tim kesedot, atau tim aman?')
for s,xx_,c in(('KESEDOT',290,(255,150,130)),('AMAN',790,(150,235,170))):g.blit(fr,g.spr(s,50,c,bg=205),xx_,1130,1)
g.src(fr,'ILUSTRASI • TIDAK BERSKALA • SUMBER: NASA',1)
add('6','52-60 dtk','Tenang, Matahari kita nggak bakal jadi black hole, kurang berat. Tadi kamu tim kesedot, atau tim aman?','Matahari menyala lagi, posisinya menyambung ke detik 0.',fr)
FP='/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf';FM='/usr/share/fonts/truetype/google-fonts/Poppins-Medium.ttf'
def lembar(I,nm,jd):
    f=lambda z,b=1:ImageFont.truetype(FP if b or not os.path.exists(FM) else FM,z);cw,gp,mg=640,40,40;ph=int(cw*1130/1080);ch=ph+345;n=(len(I)+1)//2;S=Image.new('RGB',(mg*2+cw*2+gp,150+n*(ch+gp)),(244,243,238));d=ImageDraw.Draw(S);d.text((mg,70),jd,font=f(44),anchor='lm',fill=(24,26,38))
    for i,(no,tm,na,gr,fr) in enumerate(I):
        x=mg+(i%2)*(cw+gp);y=130+(i//2)*(ch+gp);S.paste(Image.fromarray(cv2.resize(fr[140:1270],(cw,ph),interpolation=cv2.INTER_AREA)),(x,y));d.rounded_rectangle([x,y+ph+18,x+88,y+ph+66],12,fill=(24,26,38));d.text((x+44,y+ph+42),no,font=f(30),anchor='mm',fill=(255,214,90));d.text((x+104,y+ph+42),tm,font=f(28),anchor='lm',fill=(110,112,125));Y=y+ph+84
        for t,cl,s in((f(28,0),(24,26,38),na),(f(24,0),(150,84,20),'Gerak: '+gr)):
            ln='';o=[]
            for w in s.split():
                if t.getlength(ln+' '+w)>cw-6:o.append(ln);ln=w
                else:ln=(ln+' '+w).strip()
            for l in o+[ln]:d.text((x,Y),l,font=t,fill=cl);Y+=int(t.size*1.36)
            Y+=8
        assert Y<y+ch+30,(no,Y-y-ch)
    S.save(nm)
for p in P:cv2.imwrite(f'kb/p{p[0]}.png',p[4][...,::-1])
lembar(P[:4],'kb/storyboard-bumi-kesedot-1.png','Storyboard: Bumi Kesedot Nggak? (1/2)');lembar(P[4:],'kb/storyboard-bumi-kesedot-2.png','Storyboard: Bumi Kesedot Nggak? (2/2)')
