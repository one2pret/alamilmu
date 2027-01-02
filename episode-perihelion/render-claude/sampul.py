import sys;sys.argv=['x','no'];sys.path.insert(0,'/home/claude/fin3/ger');sys.path.insert(0,'/home/claude/alamilmu/panduan-render/kit')
import importlib.util as u
q=u.spec_from_file_location('gf','/home/claude/fin3/ger/film.py');g=u.module_from_spec(q);q.loader.exec_module(g)
import sampul as K,cv2,numpy as np,math;C=g.C
def orang(x):                     # siluet: satu tangan mengibaskan kaus, satu tangan terangkat
    T=(.035,.02,.03);x.set_line_cap(C.LINE_CAP_ROUND);x.set_line_join(C.LINE_JOIN_ROUND)
    def garis(P,w,c=T):x.set_source_rgb(*c);x.set_line_width(w);x.move_to(*P[0]);[x.line_to(*p) for p in P[1:]];x.stroke()
    x.set_source_rgb(*T);x.move_to(-10,1400);x.curve_to(250,1290,760,1275,1090,1380);x.line_to(1090,1930);x.line_to(-10,1930);x.close_path();x.fill()
    garis([(512,1140),(488,1225),(480,1318)],44);garis([(556,1140),(590,1222),(600,1316)],44)     # kaki
    garis([(480,1318),(456,1322)],26);garis([(600,1316),(628,1320)],26)
    x.move_to(480,935);x.curve_to(510,915,560,915,592,935);x.curve_to(590,1010,574,1060,580,1150);x.line_to(490,1150);x.curve_to(498,1060,482,1010,480,935);x.fill()  # badan
    garis([(535,930),(535,895)],34);x.arc(536,848,45,0,7);x.fill()
    garis([(496,948),(428,890),(398,790)],32);garis([(576,948),(656,908),(700,800)],32)            # lengan
    # kaus
    x.save();x.translate(764,752);x.rotate(.16);x.move_to(-40,10)
    x.curve_to(-10,30,20,28,46,0);x.line_to(118,-22);x.line_to(140,40);x.line_to(92,62);x.curve_to(108,120,84,160,112,214);x.curve_to(60,240,10,200,-44,226);x.curve_to(-30,160,-52,120,-40,70);x.line_to(-88,64);x.line_to(-84,2);x.close_path()
    x.set_source_rgb(.10,.62,.72);x.fill_preserve();x.set_source_rgb(.03,.05,.08);x.set_line_width(9);x.stroke()
    x.set_source_rgba(.03,.2,.26,.7);x.set_line_width(6);x.move_to(0,70);x.curve_to(10,120,-6,150,4,196);x.stroke();x.move_to(52,64);x.curve_to(64,110,44,150,62,200);x.stroke();x.restore()
    garis([(698,806),(708,776)],34)
def buat():
    fr=g.matahari2(33,540,960,430,1);o=g.kanvas(orang).astype(np.float32);a=o[...,3:]/255;return (fr*(1-a)+o[...,:3]*a).clip(0,255).astype(np.uint8)
if 1:
    fr=buat()
    s,c=K.konteks(np.ascontiguousarray(cv2.cvtColor(fr,cv2.COLOR_RGB2BGRA)));K.gelapkan(c);K.teks_sampul(c,'cerita',['MATAHARI LAGI','DEKAT NIH!'],['BUKA BAJU BIAR GOSONG?']);K.simpan(s,'/home/claude/fin3/ph/sampul-perihelion.png')
