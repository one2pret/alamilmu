import sys,os,importlib.util as iz
z=iz.spec_from_file_location('phf','/home/claude/fin3/ph/film.py');F=iz.module_from_spec(z);z.loader.exec_module(F);globals().update({k:v for k,v in vars(F).items() if k[:2]!='__'})
from PIL import Image,ImageDraw,ImageFont
P=[]
def add(no,tm,na,gr,fr,j,c,sb,sr,y=0):g.big(fr,j,236,1,c[1],c[0]);g.blit(fr,g.spr(sb,44,WHITE,bg=185),540,396,1);sr and g.src(fr,sr,1);P.append((no,tm,na,gr,fr))
add('1','0-8 dtk','Matahari lagi dekat-dekatnya sama Bumi. Kalau sekarang kamu buka baju di luar, bakal gosong dalam beberapa detik nggak?','Orang melompat sambil mengibaskan kaus. Gambar sama dengan sampul.',s1(1.),'MATAHARI LAGI DEKAT',(WHITE,80),'dalam beberapa detik nggak?','ILUSTRASI • TIDAK BERSKALA')
add('2','9-18 dtk','Nggak, tenang. Jaraknya masih seratus empat puluh tujuh juta kilometer. Bulan Juli nanti, waktu Bumi paling jauh, bedanya cuma sekitar tiga persen.','Kartu PERIHELION muncul dulu. Bumi berjalan ke seberang orbit, lalu kartu APHELION muncul.',s2(3.),'BEDANYA CUMA ±3%',(GOLD,86),'bedanya cuma sekitar tiga persen.','BENTUK ORBIT SESUAI ASLI • UKURAN BENDA TIDAK BERSKALA')
add('3','19-25 dtk','Di Eropa sekarang malah musim dingin. Orang sana pakai jaket tebal, padahal Mataharinya lagi paling dekat.','Salju turun, orangnya menggigil. Matahari terlihat rendah di langit.',s3(2.),'EROPA LAGI DINGIN',(WHITE,92),'Orang sana pakai jaket tebal,','ILUSTRASI')
add('4','26-32 dtk','Yang bikin musim itu kemiringan Bumi. Sekarang bagian utaranya lagi miring menjauh dari Matahari.','Sumbu Bumi miring pelan sampai 23,5 derajat, lalu Bumi berputar. Label utara dan selatan muncul.',s4(2.),'GARA-GARA MIRING',(GOLD,90),'lagi miring menjauh dari Matahari.','ILUSTRASI • TIDAK BERSKALA • SUMBER: NASA')
add('5','33-40 dtk','Tapi jangan kelamaan jemuran siang-siang juga. Kulit tetap bisa gosong, dan itu bukan gara-gara jaraknya.','Jarum jam berputar, kulitnya pelan-pelan memerah, senyumnya hilang.',s5(2.),'JANGAN KELAMAAN',(WHITE,90),'Kulit tetap bisa gosong,','ILUSTRASI')
add('6','41-45 dtk','Di tempatmu hari ini panas, atau malah hujan terus?','Dua sisi bergerak bersamaan. Label PANAS dan HUJAN muncul saat diucapkan.',s6(2.),'DI TEMPATMU GIMANA?',(WHITE,78),'atau malah hujan terus?','')
s=open('/home/claude/fin3/an/story.py').read();i=s.index("FP='/usr");j=s.index('for p in P:cv2.imwrite');import os;exec(s[i:j])
for p in P:cv2.imwrite(f'ph/p{p[0]}.png',p[4][...,::-1])
lembar(P,'ph/storyboard-perihelion.png','Storyboard: Matahari Lagi Dekat Nih')
