"""QC terukur dari MP4 final. python3 periksa.py <folder episode>"""
import sys,json,subprocess,re,numpy as np,cv2
f=sys.argv[1];n=json.load(open(f+'/naskah.json'));o=f"{f}/{n['nama']}.mp4"
sh=lambda *a:subprocess.run(a,capture_output=True,text=True)
j=json.loads(sh('ffprobe','-v','error','-show_entries','stream=codec_name,width,height,r_frame_rate,nb_frames,bit_rate','-show_entries','format=duration,size','-of','json',o).stdout);v,a=j['streams'][:2]
L=sh('ffmpeg','-nostats','-i',o,'-af','ebur128=peak=true:framelog=quiet','-f','null','-').stderr
lufs=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',L)[-1]);pk=float(re.findall(r'Peak:\s+(-?[\d.]+)',L)[-1])
z=sh('ffmpeg','-nostats','-i',o,'-vf','blackdetect=d=0.05:pix_th=0.05,freezedetect=d=0.3','-an','-f','null','-').stderr
pcm=lambda p:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',p,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,'<f4')
x,y=pcm(o),pcm(f+'/'+n['narasi']);m=min(len(x),len(y));x,y=x[:m],y[:m];c=np.fft.irfft(np.fft.rfft(x,2*m)*np.conj(np.fft.rfft(y,2*m)));k=int(np.argmax(c));ms=(k if k<m else k-2*m)/48
cap=cv2.VideoCapture(o);b=[]
while 1:
    ok,g=cap.read()
    if not ok:break
    b.append(float(g.mean()))
d=np.abs(np.diff(b));e=np.sort(np.stack([d[:-2],d[1:-1],d[2:]]),0);sen=d[1:-1]-np.maximum(d[:-2],d[2:]);i=int(np.argmax(sen))
def baris(nm,h,ok):print(('OK   ' if ok else 'CEK  ')+nm+': '+h)
baris('Format',f"{v['width']}x{v['height']} {v['r_frame_rate']} {v['codec_name']} {int(v['bit_rate'])/1e6:.1f} Mbps",(v['width'],v['height'],v['r_frame_rate'])==(1080,1920,'60/1'))
baris('Durasi',f"{float(j['format']['duration']):.2f} dtk, {int(j['format']['size'])/1e6:.1f} MB",int(j['format']['size'])<50e6)
baris('Loudness',f'{lufs} LUFS, puncak {pk} dBFS',abs(lufs+15.5)<.6 and pk<=-1)
baris('Geseran narasi',f'{ms:.1f} ms',abs(ms)<5)
baris('Hitam/beku',str(len(re.findall('black_start|freeze_start',z)))+' kejadian',not re.search('black_start|freeze_start',z))
baris('Lompatan terang',f'{sen[i]:.1f}/255 di {(i+2)/60:.2f} dtk',sen[i]<2.5)
print('TIDAK BISA DIUKUR: pengucapan, enak tidaknya musik, dan benar tidaknya fakta. Minta pemilik mendengar.')
