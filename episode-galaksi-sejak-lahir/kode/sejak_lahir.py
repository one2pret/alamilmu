"""Alam & Ilmu: "Sejak lahir, kamu sudah menempuh berapa km?" (~13 detik, 1080x1920)
Galaksi dari eng.c (mesin partikel episode galaksi Pos 1), teks gaya C dengan Pillow.
python3 sejak_lahir.py s 0 3 7 12   -> s_*.jpg (cek frame)
python3 sejak_lahir.py v out.mp4    -> video tanpa audio"""
import sys, ctypes, subprocess, numpy as np
from math import *
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, DUR = 1080, 1920, 60, 13.0
lib = ctypes.CDLL('./eng.so')
pf = lambda a: a.ctypes.data_as(ctypes.c_void_p)
buf = np.zeros((H, W, 4), np.uint8)

FI = '/usr/share/fonts/opentype/inter/'
SERIF = '/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'   # pengganti Instrument Serif (tidak terpasang)
def F(name, size): return ImageFont.truetype(FI + name, size)
GOLD = (255, 196, 90); BLUE = (140, 210, 255); WHT = (246, 246, 240); GRY = (160, 172, 186)

def cl(x): return max(0., min(1., x))
def ease(a, b, t):
    x = cl((t - a) / (b - a)); return x * x * x * (x * (6 * x - 15) + 10)
def fade(a, b, t, d=.35): return ease(a, a + d, t) * (1 - ease(b - d, b, t))

# kamera tetap, galaksi miring seperti sampul Pos 1
EL, AZ, S, CX, CY = radians(50), radians(-96), 15.5, 540, 1010
d = np.array([cos(EL) * cos(AZ), cos(EL) * sin(AZ), sin(EL)])
r = np.cross(-d, [0, 0, 1.]); r /= np.linalg.norm(r); u = np.cross(r, -d)
D = 2600 / S
F0 = radians(-38)
def TT(t): return -230 + 1.6 * t          # galaksi berputar pelan (juta tahun, ilustrasi)
def sun_angle(t): return F0 - 2 * pi * TT(t) / 230 - 2 * pi    # sama dengan F0 di t=0
def proj(p):
    q = D - p @ d; k = D / max(q, D * .06); return CX + S * k * (p @ r), CY - S * k * (p @ u)
def ring(a, R=26.): return proj(np.array([R * cos(a), R * sin(a), 0.]))

def galaxy(t):
    P = np.array([*d, *r, *u, 0, 0, 0, S, CX, CY, TT(t), 1.0, 1.0, 0.0, sun_angle(t), t, F0 - radians(27)], 'f4')
    lib.render(pf(P), pf(buf))
    return Image.fromarray(buf[:, :, 2::-1].copy())     # BGRx -> RGB

def text(dr, s, xy, font, col, a=1., anchor='mm', shadow=True):
    if a <= .004: return
    if shadow:
        for o in ((0, 3), (-2, 0), (2, 0), (0, -2)):
            dr.text((xy[0] + o[0], xy[1] + o[1]), s, font=font, fill=(0, 0, 0, int(160 * a)), anchor=anchor)
    dr.text(xy, s, font=font, fill=col + (int(255 * a),), anchor=anchor)

KMY = 828000 * 24 * 365.25      # km per tahun (NASA: 828.000 km/jam)
def miliar(km):
    v = km / 1e9
    return f'{v:,.1f}'.replace(',', 'X').replace('.', ',').replace('X', '.') if v < 100 else f'{v:,.0f}'.replace(',', '.')
AGES = [(1, 5.0), (10, 6.2), (17, 7.3), (25, 8.6)]   # (umur, detik mulai)
def age_at(t):
    if t < 4.7: return 0.
    if t >= 8.6: return 25.
    # naik halus 0 -> 25 tahun antara 4,7 dan 8,6 detik
    return 25 * ease(4.7, 8.6, t)

def frame(t):
    im = galaxy(t).convert('RGBA')
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(ov)
    a = sun_angle(t); sp = ring(a)
    # jalur yang sudah ditempuh: diperbesar jauh (ilustrasi), panjang mengikuti umur
    age = age_at(t); span = 1.15 * age / 25
    if span > .002:
        pts = [ring(a + span * i / 90) for i in range(91)]
        gl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(gl)
        g.line(pts, fill=GOLD + (150,), width=16); gl = gl.filter(ImageFilter.GaussianBlur(9)); ov = Image.alpha_composite(ov, gl); dr = ImageDraw.Draw(ov)
        dr.line(pts, fill=GOLD + (235,), width=5)
        st = ring(a + span); dr.ellipse([st[0] - 9, st[1] - 9, st[0] + 9, st[1] + 9], fill=WHT + (230,))
        al = fade(7.0, 9.4, t)
        text(dr, 'SAAT KAMU LAHIR', (st[0], st[1] - 36), F('Inter-SemiBold.otf', 28), WHT, al)
    # Matahari dan Bumi kecil
    for rr, al in ((60, 40), (34, 80), (18, 150)):
        dr.ellipse([sp[0] - rr, sp[1] - rr, sp[0] + rr, sp[1] + rr], fill=(255, 205, 110, al))
    dr.ellipse([sp[0] - 9, sp[1] - 9, sp[0] + 9, sp[1] + 9], fill=(255, 244, 210, 255))
    th = t * 2.4; e = (sp[0] + 40 * cos(th), sp[1] + 24 * sin(th))
    dr.ellipse([sp[0] - 40, sp[1] - 24, sp[0] + 40, sp[1] + 24], outline=BLUE + (130,), width=2)
    dr.ellipse([e[0] - 6, e[1] - 6, e[0] + 6, e[1] + 6], fill=(110, 180, 255, 255))
    text(dr, 'KAMU', (sp[0], sp[1] - 70), F('Inter-Bold.otf', 30), GOLD, fade(2.3, 13.5, t))

    big, small = F('Inter-Bold.otf', 72), F('Inter-SemiBold.otf', 46)
    serif = ImageFont.truetype(SERIF, 54)
    # 1. hook (0 - 2,4)
    al = fade(-1, 2.5, t)
    text(dr, 'Sejak kamu lahir,', (540, 330), big, WHT, al)
    text(dr, 'sudah berapa km', (540, 420), big, WHT, al)
    text(dr, 'kamu tempuh?', (540, 510), big, GOLD, al)
    # 2. rebahan pun bergerak (2,4 - 4,6)
    al = fade(2.4, 4.7, t)
    text(dr, 'Walau cuma rebahan,', (540, 360), big, WHT, al)
    text(dr, 'kamu ikut melaju.', (540, 450), big, BLUE, al)
    # 3. kecepatan + penghitung umur (4,6 - 9,6)
    al = fade(4.6, 9.7, t)
    text(dr, 'Matahari membawamu', (540, 320), small, WHT, al)
    text(dr, 'mengelilingi Bima Sakti', (540, 378), small, WHT, al)
    text(dr, '±828.000 km/jam', (540, 458), serif, GOLD, al)
    if al > 0:
        n = max(1, int(age + 1e-6)) if age > 0 else 0
        km = n * KMY
        text(dr, f'UMUR {n} TAHUN' if n else 'UMUR 0', (540, 1450), F('Inter-SemiBold.otf', 34), BLUE, al)
        text(dr, f'±{miliar(km)} miliar km', (540, 1530), F('Inter-Bold.otf', 84), WHT, al)
    # 4. payoff + ajakan (9,6 - 13)
    al = ease(9.6, 10.0, t)
    text(dr, 'Umur 25?', (540, 330), big, WHT, al)
    text(dr, '±181 miliar km.', (540, 420), big, GOLD, al)
    al2 = ease(10.6, 11.0, t)
    text(dr, 'Umurmu berapa? Kalikan 7,3 miliar km.', (540, 1460), F('Inter-SemiBold.otf', 40), WHT, al2)
    text(dr, 'Tulis hasilnya di komentar', (540, 1530), F('Inter-Bold.otf', 52), BLUE, ease(11.2, 11.6, t))
    # label tetap
    text(dr, 'SIMULASI  •  JALUR DIPERBESAR, TIDAK BERSKALA  •  SUMBER: NASA', (540, 1640), F('Inter-SemiBold.otf', 22), GRY, .95)
    out = Image.alpha_composite(im, ov).convert('RGB')
    return out

if __name__ == '__main__':
    if sys.argv[1] == 's':
        for v in sys.argv[2:]: frame(float(v)).save(f's_{v}.jpg', quality=90)
    else:
        o = sys.argv[2]; a = int(sys.argv[3]) if len(sys.argv) > 3 else 0; b = int(sys.argv[4]) if len(sys.argv) > 4 else int(DUR * FPS)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'veryfast', '-b:v', '8.5M', '-maxrate', '12M', '-bufsize', '16M',
                              '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', o], stdin=subprocess.PIPE)
        for i in range(a, b): p.stdin.write(np.asarray(frame(i / FPS)).tobytes())
        p.stdin.close(); assert p.wait() == 0
