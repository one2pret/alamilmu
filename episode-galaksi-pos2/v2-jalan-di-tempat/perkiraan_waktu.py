"""Waktu kata PERKIRAAN untuk sampel sebelum narasi ada. Setelah rekaman masuk, isi mulai/selesai dari Muse lalu pakai kit/sinkron.py."""
import json,os
D=os.path.dirname(os.path.abspath(__file__))
S=["Merasa tahun ini cuma jalan di tempat? Coba lihat dari galaksi.",
"Dilihat dari Matahari, Bumi memang cuma berputar. Setahun sekali, kembali ke titik yang sama.",
"Tapi Matahari juga berjalan mengelilingi galaksi, dan kamu ikut. Putaran itu terentang, sampai hampir jadi garis lurus.",
"Selama kamu tidur delapan jam, kamu maju lebih dari enam juta kilometer. Dalam setahun, sekitar tujuh miliar.",
"Kadang Bumi tertinggal di belakang Matahari. Kadang Bumi di depan. Tapi dua-duanya tetap maju.",
"Jadi, tahun ini kamu tidak jalan di tempat. Tahun depan, kamu mau sampai di mana?"]
t=0.;ad=[];K=[]
for i,s in enumerate(S):
    a=t
    for w in s.split():
        d=.105+.0535*len(w.strip('.,?'));K.append([i,w,round(t,2),round(t+d,2)]);t+=d+(.38 if w[-1] in'.?' else .16 if w[-1]==',' else 0)
    t-=.38;ad.append({'mulai':round(a,2),'selesai':round(t,2),'teks':s});t+=.5
dur=round(t-.5+1.3,1)
json.dump(K,open(D+'/kata.json','w'))
w=lambda a,k,n=0:[q[2] for q in K if q[0]==a-1 and q[1].strip('.,?')==k][n]
sfx=[['whoosh',w(3,'mengelilingi')-.1,1.2,.6],['dentum',w(3,'galaksi')+.1,.5],['whoosh',ad[0]['selesai']-.2,1.2,.5],['klik',w(2,'sama'),76,.3,.16],['whoosh',w(3,'terentang')-.1,1.9,.6],['whoosh',ad[2]['selesai'],1.1,.4],['klik',w(4,'enam'),81,.6,.16],['whoosh',w(4,'Dalam')-.25,1.1,.5],['dentum',w(4,'tujuh'),.5],['klik',w(5,'belakang'),69,.3,.14],['klik',w(5,'depan'),76,.7,.14],['whoosh',ad[4]['selesai']-.1,1.2,.5],['dentum',w(6,'Tahun'),.4]]
json.dump({'nama':'pos2-v2-sampel','narasi':'BELUM ADA','sampel':True,'durasi':dur,'adegan':ad,'sfx':sfx},open(D+'/naskah.json','w'),indent=1,ensure_ascii=False);print(dur,[(q['mulai'],q['selesai']) for q in ad])
