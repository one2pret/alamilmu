"""Alam & Ilmu, "Diregangkan Seperti Spageti": video penuh gaya C (Manim).

Render:  GAYA tidak dipakai. Jalankan
    manim -qh --disable_caching -o video.mp4 blackhole_gaya_c.py BlackHoleGayaC
lalu campur audio dengan mix_audio.py (narasi Brave + suara latar buatan sendiri).

Semua gerak dikendalikan satu jam T (detik narasi), jadi teks, animasi, dan suara sinkron.
Skala jujur: tubuh tidak pernah tampak lebih besar dari Matahari atau lubang hitam.
Kalau tubuh perlu terlihat di samping benda langit, ia tampil di kaca pembesar berlabel
"kamu · diperbesar". Angka di layar hanya dari SUMBER.md.
"""
import numpy as np
from manim import *

config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16
config.frame_rate = 30
config.background_color = "#07080C"

DUR = 51.46
SERIF = "Instrument Serif"
SANS = "Inter"
IVORY = "#F3EEE4"
MUTED = "#8C8A86"
ACCENT = "#E9A76B"
DOT = "#E8E4DA"
GLOW = "#FF9A3C"

R_SUN = 696_000.0          # km
R_BH = 29.5                # km, jari-jari horizon 10x massa Matahari (SUMBER.md)
BREAK_KM = 1660.0          # km, tubuh mulai hancur (SUMBER.md, 100 g)
R_SGR = 12.69e6            # km, jari-jari horizon Sagittarius A* (SUMBER.md, ±12,7 juta km)

rng = np.random.default_rng(11)


# ----------------------------------------------------------------- utilitas
def clamp01(x):
    return np.clip(x, 0.0, 1.0)


def smooth(x):
    x = clamp01(x)
    return x * x * (3 - 2 * x)


def fade(t, t0, d=0.45):
    return smooth((t - t0) / d)


def window(t, a, b, fi=0.45, fo=0.45):
    return fade(t, a, fi) * (1 - fade(t, b - fo, fo))


def lerp(a, b, u):
    return a + (b - a) * u


def loglerp(a, b, u):
    return float(np.exp(lerp(np.log(a), np.log(b), u)))


def nice_bar(k, target=1.5):
    raw = k * target
    e = 10 ** np.floor(np.log10(raw))
    for m in (5, 2, 1):
        if m * e <= raw:
            return m * e
    return e


def fmt_km(x):
    return f"{int(round(x)):,}".replace(",", ".") + " km"


# ----------------------------------------------------------------- kata & waktu
# (frasa, mulai, selesai) dari jeda suara narasi Brave 51,46 dtk; kata dibagi per panjang huruf.
CHUNKS = [
    ("Kalau kamu jatuh ke lubang hitam,", 0.05, 1.53),
    ("kakimu ditarik jauh lebih kuat daripada kepalamu.", 1.91, 4.74),
    ("Stephen Hawking membayangkan astronaut yang jatuh ke dalamnya:", 4.93, 7.81),
    ("tubuhnya diregangkan seperti spageti.", 8.23, 10.11),
    ("Namanya", 10.59, 11.02),
    ("spaghettifikasi.", 11.22, 12.26),
    ("Penyebabnya gaya yang sama yang membuat laut pasang surut.", 12.45, 15.38),
    ("Tarikan Bulan lebih kuat di sisi Bumi yang dekat.", 15.83, 18.03),
    ("Di lubang hitam,", 18.64, 19.43),
    ("bedanya ekstrem.", 19.59, 20.58),
    ("Di lubang hitam kecil,", 20.78, 22.06),
    ("sepuluh", 22.16, 22.36),
    ("kali massa Matahari,", 22.41, 23.43),
    ("jari-jari", 23.79, 24.26),
    ("pintunya hanya", 24.32, 24.98),
    ("tiga", 25.12, 25.35),
    ("puluh kilometer.", 25.41, 26.12),
    ("Tapi", 26.54, 26.72),
    ("tubuhmu sudah hancur ribuan kilometer", 26.81, 28.73),
    ("sebelum sampai", 28.79, 29.65),
    ("ke pintu", 29.72, 30.05),
    ("itu.", 30.15, 30.28),
    ("Anehnya,", 30.45, 30.99),
    ("lubang hitam raksasa di pusat galaksi kita,", 31.29, 33.40),
    ("empat koma tiga juta kali massa Matahari,", 33.73, 35.76),
    ("pintunya dua belas koma tujuh juta kilometer.", 36.18, 38.51),
    ("Di pintu itu,", 39.07, 39.74),
    ("beda tarikan kaki dan kepalamu hampir nol.", 40.03, 42.33),
    ("Kamu masuk dalam keadaan utuh.", 42.82, 44.45),
    ("Tapi sekali masuk,", 44.68, 45.54),
    ("tidak ada jalan kembali.", 45.71, 46.72),
    ("Dan apa yang terjadi di dalamnya,", 47.17, 48.64),
    ("sampai hari ini belum ada yang tahu pasti.", 48.95, 50.97),
]
WORDS = []
for text, a, b in CHUNKS:
    ws = text.split()
    total = sum(len(w) + 1 for w in ws)
    acc = 0
    for w in ws:
        WORDS.append((w, a + (b - a) * acc / total))
        acc += len(w) + 1
WT = {}  # kata pertama yang cocok -> waktu, untuk pemicu label
for w, ts in WORDS:
    WT.setdefault(w.strip(",.:").lower(), ts)

BLOCKS = [
    (["Kalau kamu jatuh ke lubang hitam,"], 0.0, 1.75),
    (["kakimu ditarik jauh lebih kuat", "daripada kepalamu."], 1.75, 4.85),
    (["Stephen Hawking membayangkan", "astronaut yang jatuh ke dalamnya:"], 4.85, 8.0),
    (["tubuhnya diregangkan", "seperti spageti."], 8.0, 10.4),
    (["Namanya spaghettifikasi."], 10.4, 12.4),
    (["Penyebabnya gaya yang sama", "yang membuat laut pasang surut."], 12.4, 15.6),
    (["Tarikan Bulan lebih kuat", "di sisi Bumi yang dekat."], 15.6, 18.4),
    (["Di lubang hitam, bedanya ekstrem."], 18.4, 20.72),
    (["Di lubang hitam kecil,", "sepuluh kali massa Matahari,"], 20.72, 23.67),
    (["jari-jari pintunya hanya", "tiga puluh kilometer."], 23.67, 26.37),
    (["Tapi tubuhmu sudah hancur", "ribuan kilometer"], 26.37, 28.76),
    (["sebelum sampai ke pintu itu."], 28.76, 30.40),
    (["Anehnya, lubang hitam raksasa", "di pusat galaksi kita,"], 30.40, 33.55),
    (["empat koma tiga juta", "kali massa Matahari,"], 33.55, 35.95),
    (["pintunya dua belas koma", "tujuh juta kilometer."], 35.95, 38.8),
    (["Di pintu itu, beda tarikan", "kaki dan kepalamu hampir nol."], 38.8, 42.6),
    (["Kamu masuk dalam keadaan utuh."], 42.6, 44.64),
    (["Tapi sekali masuk,", "tidak ada jalan kembali."], 44.64, 46.95),
    (["Dan apa yang terjadi", "di dalamnya,"], 46.95, 48.8),
    (["sampai hari ini belum ada", "yang tahu pasti."], 48.8, 51.25),
]


# ----------------------------------------------------------------- bentuk
def figure_points(height, center, step, jitter):
    s = height / 260.0
    poly = [(30, 48), (50, 42), (70, 48), (80, 122), (70, 124), (65, 82), (64, 150), (62, 244), (52, 244),
            (50, 162), (48, 244), (38, 244), (36, 150), (35, 82), (30, 124), (20, 122)]
    poly = np.array([((x - 50) * s, -(y - 130) * s) for x, y in poly])
    hc, hr = np.array([0.0, -(22 - 130) * s]), 18 * s

    def inside(px, py):
        c = False
        for i in range(len(poly)):
            x1, y1 = poly[i]
            x2, y2 = poly[(i + 1) % len(poly)]
            if (y1 > py) != (y2 > py) and px < x1 + (py - y1) * (x2 - x1) / (y2 - y1):
                c = not c
        return c

    pts = []
    for yy in np.arange(-130 * s, 130 * s, step):
        for xx in np.arange(-35 * s, 35 * s, step):
            jx, jy = xx + rng.uniform(-jitter, jitter), yy + rng.uniform(-jitter, jitter)
            if inside(jx, jy) or np.hypot(jx - hc[0], jy - hc[1]) < hr:
                pts.append((jx, jy))
    return np.array(pts) + np.array(center)


def disk_points(n, center, radius):
    i = np.arange(n) + 0.5
    r = radius * np.sqrt(i / n)
    a = i * np.pi * (3 - np.sqrt(5))
    return np.stack([center[0] + r * np.cos(a), center[1] + r * np.sin(a)], axis=1)


FIG_C = np.array([0.0, 1.0])
FIG = figure_points(3.4, FIG_C, 0.072, 0.012)
N = len(FIG)
FIG_TOP = FIG[:, 1].max()
EARTH_C = np.array([0.0, -0.4])
EARTH_R = 1.6
EARTH = disk_points(N, EARTH_C, EARTH_R)
order = np.argsort(FIG[:, 1])            # pasangkan titik: bawah ke bawah supaya morf rapi
EARTH = EARTH[np.argsort(EARTH[:, 1])][np.argsort(order)]
SCATTER = np.stack([rng.uniform(-4.5, 4.5, N), rng.uniform(-6, 7, N)], axis=1)


def stretched(s):
    """Tubuh meregang ke bawah, kepala sebagai jangkar."""
    x = FIG_C[0] + (FIG[:, 0] - FIG_C[0]) * (1 - 0.42 * s)
    y = FIG_TOP + (FIG[:, 1] - FIG_TOP) * (1 + 0.9 * s)
    return np.stack([x, y], axis=1)


# Kaca pembesar adegan 4 (dipakai juga untuk serah terima tubuh di akhir adegan 3)
IC4 = np.array([2.85, 3.3])
IR4 = 1.4
LOUPE_FIG4 = figure_points(1.75, (IC4[0] - 0.05, IC4[1] + 0.05), 0.045, 0.008)
N4 = len(LOUPE_FIG4)

# Kaca pembesar adegan 5
IC5 = np.array([2.75, 1.2])
IR5 = 1.3
LOUPE_FIG5 = figure_points(1.5, (IC5[0], IC5[1] + 0.15), 0.045, 0.008)
N5 = len(LOUPE_FIG5)


def main_body(t):
    """Posisi dan opasitas partikel tubuh utama (adegan 1-3, dan loop di akhir)."""
    drift = np.array([0.0, -0.12 * smooth(t / 8.0)])
    if t < 8.2:
        P, op = FIG + drift, 1.0
    elif t < 12.4:
        P, op = stretched(smooth((t - 8.2) / 1.9)) + drift, 1.0
    elif t < 13.5:
        u = smooth((t - 12.4) / 1.1)
        P, op = lerp(stretched(1.0) + drift, EARTH, u), 1.0
    elif t < 18.64:
        P, op = EARTH.copy(), 1.0
    elif t < 19.6:
        P, op = lerp(EARTH, FIG, smooth((t - 18.64) / 0.96)), 1.0
    elif t < 20.72:
        P, op = FIG.copy(), 1.0
    elif t < 21.9:
        u = smooth((t - 20.72) / 1.0)
        target = LOUPE_FIG4[np.linspace(0, N4 - 1, N).astype(int)]
        P = lerp(FIG, target, u)
        op = 1 - fade(t, 21.45, 0.4)
    elif t < 50.55:
        return None, 0.0
    else:
        u = smooth((t - 50.55) / 0.85)
        P, op = lerp(SCATTER, FIG, u), u
    return P, op


# ----------------------------------------------------------------- kamera adegan 4 (satuan km)
def cam4(t):
    t = t - 20.72
    if t < 2.75:
        return loglerp(2.0e5, 1.75e5, smooth(t / 2.75)), -3.0
    if t < 4.35:
        u = smooth((t - 2.75) / 1.6)
        return loglerp(1.75e5, 33.0, u), lerp(-3.0, 0.4, u)
    if t < 5.82:
        return loglerp(33.0, 30.0, smooth((t - 4.35) / 1.47)), 0.4
    u = smooth((t - 5.82) / 0.9)
    return loglerp(30.0, 221.0, u), lerp(0.4, -4.6, u)


def s4(p_km, t):
    k, y = cam4(t)
    return np.array([p_km[0] / k, y + p_km[1] / k, 0.0])


SUN4 = np.array([-3.6e5, 1.05e6])


# ----------------------------------------------------------------- kamera adegan 5 (satuan km)
K5_END = 1.6e6
def cam5(t):
    """(k, pusat lubang hitam di layar). Mulai dekat tepi horizon, lalu mundur."""
    if t < 44.64:
        u = smooth((t - 31.0) / 3.6)
        k = loglerp(2.2e5, K5_END, u)
        edge = lerp(0.6, 4.3, u)           # tepi atas horizon di layar
        cy = edge - R_SGR / k
        return k, np.array([0.0, cy])
    # adegan 6: masuk ke dalam gelap
    u = smooth((t - 44.64) / 2.2)
    k = loglerp(K5_END, 4.0e5, u)
    edge = lerp(4.3, 10.0, u)
    return k, np.array([0.0, edge - R_SGR / k])


SUN5 = np.array([4.88e6, 1.573e7])   # posisi Matahari untuk perbandingan ukuran (bukan jarak)


class BlackHoleGayaC(Scene):
    def construct(self):
        T = ValueTracker(0.0)
        t = lambda: T.get_value()

        def serif(txt, size, color=IVORY, slant=NORMAL):
            return Text(txt, font=SERIF, font_size=size, color=color, slant=slant)

        def sans(txt, size, color=IVORY, weight=NORMAL):
            return Text(txt, font=SANS, font_size=size, color=color, weight=weight)

        def timed(m, t_in, t_out=None, rise=0.12, fi=0.45, fo=0.4):
            base = m.get_center().copy()

            def upd(mm):
                tt = t()
                a = fade(tt, t_in, fi)
                if t_out is not None:
                    a *= 1 - fade(tt, t_out - fo, fo)
                mm.move_to(base + UP * rise * (1 - a))
                mm.set_opacity(a)
            m.add_updater(upd)
            self.add(m)
            return m

        # bintang latar
        self.add(VGroup(*[
            Dot([rng.uniform(-4.6, 4.6), rng.uniform(-8.2, 8.2), 0], radius=rng.uniform(0.006, 0.016),
                color="#FFF4E6", fill_opacity=rng.uniform(0.15, 0.5)) for _ in range(170)
        ]))

        # cahaya hangat dari bawah (lubang hitam di luar layar): adegan 1-2 dan awal loop
        def under_glow():
            tt = t()
            a = max(1 - fade(tt, 11.8, 0.8), fade(tt, 50.4, 0.9))
            g = VGroup(*[Circle(radius=r, stroke_width=0, fill_color=GLOW, fill_opacity=0.022 * a)
                         .move_to([0, -10.5, 0]) for r in np.linspace(2.5, 6.5, 12)])
            return g
        self.add(always_redraw(under_glow))

        # ============================================================ adegan 1-3: tubuh utama
        dots = VGroup(*[Dot(radius=0.024, color=DOT) for _ in range(N)])
        base_op = rng.uniform(0.7, 1.0, N)

        def dots_upd(m):
            P, op = main_body(t())
            if P is None:
                for d in m:
                    d.set_fill(opacity=0)
                return
            for i, d in enumerate(m):
                d.move_to([P[i, 0], P[i, 1], 0])
                d.set_fill(opacity=float(base_op[i] * op))
        dots.add_updater(dots_upd)
        self.add(dots)

        # panah kaki/kepala pada tubuh utama (adegan 1 dan akhir adegan 3)
        def body_arrows():
            tt = t()
            a1 = window(tt, 1.6, 8.4, 0.4, 0.4)
            a3 = window(tt, 19.4, 20.9, 0.3, 0.3)
            a = max(a1, a3)
            if a <= 0:
                return VGroup()
            P, _ = main_body(tt)
            top, bot = P[:, 1].max(), P[:, 1].min()
            L = lerp(0.6, 1.3, smooth((tt - 1.9) / 2.5)) if tt < 10 else 1.8
            x = 0.85
            ah = Arrow([x, top - 0.02, 0], [x, top - 0.34, 0], buff=0, color=ACCENT, stroke_width=3,
                       max_tip_length_to_length_ratio=0.45, max_stroke_width_to_length_ratio=20)
            af = Arrow([x, bot + 0.3, 0], [x, bot + 0.3 - L, 0], buff=0, color=ACCENT, stroke_width=6,
                       max_tip_length_to_length_ratio=0.25, max_stroke_width_to_length_ratio=20)
            lh = sans("kepala", 26, ACCENT).next_to(ah, RIGHT, buff=0.1)
            lf = sans("kaki", 34, ACCENT, weight=MEDIUM).next_to(af, RIGHT, buff=0.1)
            ah.set_opacity(a * fade(tt, WT["kepalamu"], 0.35) if tt < 10 else a)
            lh.set_opacity(a * fade(tt, WT["kepalamu"], 0.35) if tt < 10 else a)
            af.set_opacity(a * fade(tt, WT["kakimu"], 0.35) if tt < 10 else a)
            lf.set_opacity(a * fade(tt, WT["kakimu"], 0.35) if tt < 10 else a)
            return VGroup(ah, af, lh, lf)
        self.add(always_redraw(body_arrows))

        # adegan 2: Hawking + kartu judul
        name = serif("Stephen Hawking", 64).move_to([0, 6.25, 0])
        book = serif("A Brief History of Time", 36, MUTED, ITALIC).next_to(name, DOWN, buff=0.12)
        timed(name, 5.0, 10.9)
        timed(book, 5.4, 10.9)
        title = serif("Spaghettifikasi", 110).move_to([0, 5.9, 0])
        timed(title, WT["spaghettifikasi"] - 0.05, 12.6, rise=0.2)

        # adegan 3: Bulan, tonjolan laut, panah tarikan
        moon = VGroup(*[Dot([p[0], p[1], 0], radius=0.02, color=DOT)
                        for p in disk_points(46, (0.0, 4.7), 0.43)])
        moon.add_updater(lambda m: m.set_opacity(window(t(), 12.9, 18.9, 0.6, 0.5)))
        self.add(moon)
        bulge = DashedVMobject(Ellipse(width=2 * EARTH_R + 0.25, height=2 * EARTH_R + 0.75, color=IVORY,
                                       stroke_width=2).move_to([EARTH_C[0], EARTH_C[1], 0]), num_dashes=60)
        bulge.add_updater(lambda m: m.set_stroke(opacity=0.75 * window(t(), WT["laut"], 18.9, 0.6, 0.5)))
        self.add(bulge)
        lab_tide = serif("Gaya pasang surut", 60).move_to([0, 6.4, 0])
        timed(lab_tide, 12.6, 18.7)
        note3 = serif("ukuran dan jarak tidak sesuai skala", 26, MUTED, ITALIC).move_to([0, -3.0, 0])
        timed(note3, 13.2, 18.7, rise=0)

        def tide_arrows():
            tt = t()
            a = window(tt, WT["tarikan"], 18.8, 0.4, 0.4)
            if a <= 0:
                return VGroup()
            g = VGroup()
            x = -2.45
            for (y, L, lab) in ((EARTH_C[1] + EARTH_R, 0.95, "dekat"), (EARTH_C[1], 0.62, None),
                                (EARTH_C[1] - EARTH_R, 0.38, "jauh")):
                ar = Arrow([x, y, 0], [x, y + L, 0], buff=0, color=ACCENT, stroke_width=4,
                           max_tip_length_to_length_ratio=0.3, max_stroke_width_to_length_ratio=20)
                g.add(ar, DashedLine([x + 0.1, y, 0], [EARTH_C[0], y, 0], dash_length=0.05,
                                     color=MUTED, stroke_width=1))
                if lab:
                    g.add(serif(lab, 28, MUTED, ITALIC).next_to(ar, LEFT, buff=0.1))
            g.set_opacity(a)
            return g
        self.add(always_redraw(tide_arrows))

        # ============================================================ adegan 4: lubang hitam kecil
        W4 = (20.72, 30.75)

        def sun4():
            tt = t()
            a = window(tt, W4[0], 23.6, 0.6, 0.3)
            if a <= 0:
                return VGroup()
            k, _ = cam4(tt)
            c = s4(SUN4, tt)
            r = R_SUN / k
            g = VGroup()
            if c[1] - r > 9 or r > 60:
                return g
            for f in np.linspace(1.45, 1.03, 8):
                g.add(Circle(radius=r * f, stroke_width=0, fill_color=GLOW, fill_opacity=0.035 * a).move_to(c))
            for f, col in ((1.0, "#FFB25C"), (0.93, "#FFC877"), (0.8, "#FFDCA0"), (0.6, "#FFEBC8")):
                g.add(Circle(radius=r * f, stroke_width=0, fill_color=col, fill_opacity=a).move_to(c))
            return g
        self.add(always_redraw(sun4))
        self.bring_to_front(dots)

        def hole4():
            tt = t()
            a = window(tt, W4[0], W4[1], 0.6, 0.5)
            if a <= 0:
                return VGroup()
            k, y = cam4(tt)
            r = R_BH / k
            p = np.array([0.0, y, 0])
            g = VGroup()
            gr = max(r * 3.2, 0.18)
            for f in np.linspace(1.0, 0.25, 10):
                g.add(Circle(radius=gr * f, stroke_width=0, fill_color=GLOW, fill_opacity=0.03 * a).move_to(p))
            if r < 0.025:
                g.add(Dot(p, radius=0.035, color="#FFE2B0", fill_opacity=a))
                ring = 1 - fade(tt, 23.9, 0.5)
                g.add(Circle(radius=0.2, color=IVORY, stroke_width=1.5, stroke_opacity=0.8 * ring * a).move_to(p))
                return g
            dw, dh = r * 7.0, r * 1.1
            sw = max(2, 5 * min(1, r))
            g.add(Ellipse(width=dw, height=dh, stroke_color=ACCENT, stroke_width=sw, stroke_opacity=0.9 * a).move_to(p))
            g.add(Ellipse(width=dw * 0.72, height=dh * 0.72, stroke_color="#F6D2A2", stroke_width=max(1.5, 3 * min(1, r)),
                          stroke_opacity=0.8 * a).move_to(p))
            g.add(Circle(radius=r, fill_color=BLACK, fill_opacity=a, stroke_color=ACCENT,
                         stroke_width=max(1.5, 2.5 * min(1, r)), stroke_opacity=a).move_to(p))
            g.add(ParametricFunction(lambda u: p + np.array([dw / 2 * np.cos(u), dh / 2 * np.sin(u), 0]),
                                     t_range=[PI, TAU], stroke_color=ACCENT, stroke_width=sw, stroke_opacity=0.9 * a))
            if tt > 24.3 and r > 0.05:
                ln = Line(p, p + RIGHT * r * smooth((tt - 24.3) / 0.7), color=ACCENT, stroke_width=4)
                ln.set_stroke(opacity=a * (1 - fade(tt, 26.4, 0.4)))
                g.add(ln)
            return g
        self.add(always_redraw(hole4))

        lab_sun = serif("Matahari", 48).move_to([-1.8, -2.0, 0])
        timed(lab_sun, 20.95, 23.5)
        lab_bh = serif("Lubang hitam", 44).next_to([0.3, -3.0, 0], RIGHT, buff=0.12)
        lab_bh_m = sans("massa 10× Matahari", 26, MUTED).next_to(lab_bh, DOWN, aligned_edge=LEFT, buff=0.14)
        timed(lab_bh, 21.2, 23.5)
        timed(lab_bh_m, WT["sepuluh"], 23.5)
        cmp4 = serif("perbandingan ukuran, bukan jarak", 26, MUTED, ITALIC).move_to([0, -2.5, 0])
        timed(cmp4, 21.3, 23.5, rise=0)
        lab_r1 = serif("Jari-jari pintu", 50).move_to([0, -1.25, 0])
        lab_r2 = sans("±30 km", 34, ACCENT, weight=MEDIUM).next_to(lab_r1, DOWN, buff=0.18)
        lab_m4 = sans("10× MASSA MATAHARI", 22, MUTED, weight=MEDIUM).next_to(lab_r2, DOWN, buff=0.2)
        timed(lab_r1, WT["jari-jari"], 26.6)
        timed(lab_r2, WT["tiga"], 26.6)
        timed(lab_m4, 24.2, 26.6)
        top1 = serif("Hancur ribuan km", 72)
        top2 = serif("sebelum pintu", 72, ACCENT, ITALIC)
        VGroup(top1, top2).arrange(DOWN, buff=0.06).move_to([0, 5.35, 0])
        timed(top1, WT["hancur"], 30.55)
        timed(top2, WT["hancur"] + 0.25, 30.55)

        # kaca pembesar adegan 4
        loupe_op4 = lambda tt: window(tt, 21.0, 29.9, 0.5, 0.5)
        loupe4 = Circle(radius=IR4, stroke_color=IVORY, stroke_width=1.5, fill_color="#0D0F15",
                        fill_opacity=0.92).move_to([IC4[0], IC4[1], 0])
        loupe4.add_updater(lambda m: (m.set_stroke(opacity=0.8 * loupe_op4(t())),
                                      m.set_fill(opacity=0.92 * loupe_op4(t()))))
        loupe4_lab = serif("kamu · diperbesar", 30, IVORY, ITALIC).next_to(loupe4, DOWN, buff=0.14)
        loupe4_lab.add_updater(lambda m: m.set_opacity(loupe_op4(t())))
        ytop4 = LOUPE_FIG4[:, 1].max()
        hn4 = (LOUPE_FIG4[:, 1] - LOUPE_FIG4[:, 1].min()) / (ytop4 - LOUPE_FIG4[:, 1].min())
        tgo4 = 27.47 + hn4 * 1.4 + rng.uniform(0, 0.3, N4)
        vx4 = rng.uniform(-0.05, 0.05, N4)
        d4 = VGroup(*[Dot(radius=0.016, color=DOT) for _ in range(N4)])

        def body4(tt):
            st = smooth((tt - 26.54) / 1.0)
            x = IC4[0] - 0.05 + (LOUPE_FIG4[:, 0] - IC4[0] + 0.05) * (1 - 0.45 * st)
            y = ytop4 + (LOUPE_FIG4[:, 1] - ytop4) * (1 + 0.55 * st)
            p = clamp01((tt - tgo4) / 1.3)
            return x + vx4 * p, y - 2.6 * p ** 2, p

        def d4_upd(m):
            tt = t()
            a = loupe_op4(tt) * fade(tt, 21.45, 0.35)
            if a <= 0:
                for d in m:
                    d.set_fill(opacity=0)
                return
            x, y, p = body4(tt)
            dd = np.hypot(x - IC4[0], y - IC4[1])
            ins = 1 - smooth((dd - (IR4 - 0.22)) / 0.2)
            op = a * ins * (0.55 + 0.45 * (1 - p))
            for i, d in enumerate(m):
                d.move_to([x[i], y[i], 0])
                d.set_fill(opacity=float(op[i]))
        d4.add_updater(d4_upd)

        def loupe4_arrows():
            tt = t()
            a = loupe_op4(tt) * (1 - fade(tt, 26.54, 0.4)) * fade(tt, 21.6, 0.4)
            if a <= 0:
                return VGroup()
            x, y, _ = body4(tt)
            top, bot = y.max(), y.min()
            ax = IC4[0] - 0.55
            Lk = 0.45 + 0.3 * smooth((tt - 20.72) / 5.8)
            a1 = Arrow([ax, top - 0.02, 0], [ax, top - 0.2, 0], buff=0, color=ACCENT, stroke_width=2.5,
                       max_tip_length_to_length_ratio=0.5, max_stroke_width_to_length_ratio=20)
            a2 = Arrow([ax, bot + 0.25, 0], [ax, bot + 0.25 - Lk, 0], buff=0, color=ACCENT, stroke_width=5,
                       max_tip_length_to_length_ratio=0.35, max_stroke_width_to_length_ratio=20)
            g = VGroup(a1, a2, sans("kepala", 22, ACCENT).next_to(a1, LEFT, buff=0.06),
                       sans("kaki", 28, ACCENT, weight=MEDIUM).next_to(a2, LEFT, buff=0.06))
            g.set_opacity(a)
            return g
        self.add(loupe4, d4, always_redraw(loupe4_arrows), loupe4_lab)

        def you4():
            tt = t()
            a = window(tt, 26.9, 29.9, 0.4, 0.5)
            if a <= 0:
                return VGroup()
            alt = BREAK_KM + 220 * (1 - smooth((tt - 26.54) / 0.95))
            p = s4(np.array([0.0, alt]), tt)
            g = VGroup(Dot(p, radius=0.03, color=IVORY), Circle(radius=0.13, color=IVORY, stroke_width=1.2).move_to(p),
                       DashedLine(p + np.array([0.1, 0.09, 0]), np.array([IC4[0] - 0.95, IC4[1] - 1.0, 0]),
                                  dash_length=0.06, color=IVORY, stroke_width=1.2))
            g.set_opacity(a)
            return g
        self.add(always_redraw(you4))

        M = 160
        ms_t0 = 27.47 + rng.uniform(0, 2.2, M)
        ms_ang = rng.uniform(0, TAU, M)
        stream = VGroup(*[Dot(radius=0.014, color="#F4E3C8") for _ in range(M)])

        def stream_upd(m):
            tt = t()
            p = clamp01((tt - ms_t0) / 1.4)
            fo = 1 - fade(tt, 30.2, 0.4)
            for i, d in enumerate(m):
                if p[i] <= 0 or p[i] >= 1 or fo <= 0:
                    d.set_fill(opacity=0)
                    continue
                alt = BREAK_KM * (1 - p[i] ** 1.6)
                a = ms_ang[i] + 6 * p[i]
                rad = 6.0 * R_BH * p[i] ** 3
                d.move_to(s4(np.array([rad * np.cos(a), alt + 0.25 * rad * np.sin(a)]), tt))
                d.set_fill(opacity=0.85 * (1 - p[i] ** 4) * fo)
        stream.add_updater(stream_upd)
        self.add(stream)

        def dist4():
            tt = t()
            a = window(tt, WT["sebelum"], 30.6, 0.5, 0.4)
            if a <= 0:
                return VGroup()
            top = s4(np.array([0.0, BREAK_KM]), tt)
            bot = s4(np.array([0.0, R_BH]), tt)
            x = -0.9
            g = VGroup(DashedLine([x, top[1], 0], [x, bot[1], 0], dash_length=0.1, color=MUTED, stroke_width=2),
                       Line([x - 0.12, top[1], 0], [x + 0.12, top[1], 0], color=MUTED, stroke_width=2),
                       Line([x - 0.12, bot[1], 0], [x + 0.12, bot[1], 0], color=MUTED, stroke_width=2))
            g.set_opacity(a)
            return g
        self.add(always_redraw(dist4))

        # ============================================================ adegan 5: Sagittarius A*
        def sgr():
            tt = t()
            a = fade(tt, 30.85, 0.6) * (1 - fade(tt, 50.2, 0.5))
            if a <= 0:
                return VGroup()
            k, c = cam5(tt)
            R = R_SGR / k
            p = np.array([c[0], c[1], 0])
            g = VGroup()
            for f in np.linspace(1.5, 1.04, 10):
                g.add(Circle(radius=R * f, stroke_width=0, fill_color=GLOW, fill_opacity=0.028 * a).move_to(p))
            g.add(Circle(radius=R * 1.06, stroke_color=ACCENT, stroke_width=3, stroke_opacity=0.55 * a).move_to(p))
            g.add(Circle(radius=R, fill_color=BLACK, fill_opacity=a, stroke_color="#F6D2A2", stroke_width=2,
                         stroke_opacity=0.9 * a).move_to(p))
            # garis jari-jari
            if 36.18 < tt < 44.9:   # muncul saat "pintunya" di adegan 5
                u = smooth((tt - 36.18) / 0.8)
                ln = Line(p, p + UP * R * u, color=ACCENT, stroke_width=3)
                ln.set_stroke(opacity=a * (1 - fade(tt, 44.4, 0.4)))
                g.add(ln)
            return g
        self.add(always_redraw(sgr))

        def sun5():
            tt = t()
            a = window(tt, 33.2, 39.0, 0.6, 0.5)
            if a <= 0:
                return VGroup()
            k, c = cam5(tt)
            p = np.array([c[0] + SUN5[0] / k, c[1] + SUN5[1] / k, 0])
            r = R_SUN / k
            g = VGroup(*[Circle(radius=r * f, stroke_width=0, fill_color=GLOW, fill_opacity=0.05 * a).move_to(p)
                         for f in (2.2, 1.7, 1.3)])
            g.add(Circle(radius=r, stroke_width=0, fill_color="#FFD08A", fill_opacity=a).move_to(p))
            g.add(serif("Matahari", 30, IVORY, ITALIC).set_opacity(a).next_to(p, DOWN, buff=r + 0.12))
            return g
        self.add(always_redraw(sun5))
        cmp5 = serif("perbandingan ukuran, bukan jarak", 24, MUTED, ITALIC).move_to([2.1, 4.95, 0])
        timed(cmp5, 34.0, 39.0, rise=0)

        lab5a = serif("Sagittarius A*", 64).move_to([0, 6.75, 0])
        lab5b = sans("4,3 juta × massa Matahari", 26, MUTED).next_to(lab5a, DOWN, buff=0.14)
        timed(lab5a, 31.6, 44.6)
        timed(lab5b, WT["empat"], 44.6)
        lab5c = serif("Jari-jari pintu", 44).move_to([-2.0, 2.4, 0])
        lab5d = sans("±12,7 juta km", 30, ACCENT, weight=MEDIUM).next_to(lab5c, DOWN, buff=0.12)
        timed(lab5c, 36.18, 39.0)
        timed(lab5d, 36.6, 39.0)
        src5 = sans("massa: GRAVITY · citra: EHT", 18, MUTED).move_to([0, -7.25, 0])
        timed(src5, 33.0, 44.6, rise=0)

        # kaca pembesar adegan 5: tubuh utuh di pintu
        loupe_op5 = lambda tt: window(tt, 38.9, 44.75, 0.5, 0.45)
        loupe5 = Circle(radius=IR5, stroke_color=IVORY, stroke_width=1.5, fill_color="#0D0F15",
                        fill_opacity=0.94).move_to([IC5[0], IC5[1], 0])
        loupe5.add_updater(lambda m: (m.set_stroke(opacity=0.8 * loupe_op5(t())),
                                      m.set_fill(opacity=0.94 * loupe_op5(t()))))
        loupe5_lab = serif("kamu · diperbesar", 30, IVORY, ITALIC).next_to(loupe5, DOWN, buff=0.14)
        loupe5_lab.add_updater(lambda m: m.set_opacity(loupe_op5(t())))
        d5 = VGroup(*[Dot(radius=0.016, color=DOT) for _ in range(N5)])
        door_y = IC5[1] - 0.25

        def d5_upd(m):
            tt = t()
            a = loupe_op5(tt)
            dy = -1.25 * smooth((tt - 42.82) / 1.5)
            for i, d in enumerate(m):
                x, y = LOUPE_FIG5[i, 0], LOUPE_FIG5[i, 1] + dy
                ins = 1 - smooth((np.hypot(x - IC5[0], y - IC5[1]) - (IR5 - 0.2)) / 0.18)
                below = 0.35 if y < door_y else 1.0   # di bawah garis pintu: lebih redup
                d.move_to([x, y, 0])
                d.set_fill(opacity=float(a * ins * below))
        d5.add_updater(d5_upd)

        def loupe5_extra():
            tt = t()
            a = loupe_op5(tt)
            if a <= 0:
                return VGroup()
            g = VGroup()
            door = DashedLine([IC5[0] - IR5 + 0.15, door_y, 0], [IC5[0] + IR5 - 0.15, door_y, 0],
                              dash_length=0.08, color=ACCENT, stroke_width=2)
            g.add(door, serif("pintu", 26, ACCENT, ITALIC).next_to([IC5[0] + IR5 - 0.2, door_y, 0], UP, buff=0.05)
                  .align_to([IC5[0] + IR5 - 0.25, 0, 0], RIGHT))
            aa = fade(tt, WT["beda"], 0.4) * (1 - fade(tt, 42.82, 0.4))
            if aa > 0:
                ys = LOUPE_FIG5[:, 1]
                ax = IC5[0] - 0.42
                for y0, lab in ((ys.max(), "kepala"), (ys.min() + 0.15, "kaki")):
                    ar = Arrow([ax, y0, 0], [ax, y0 - 0.16, 0], buff=0, color=ACCENT, stroke_width=2.5,
                               max_tip_length_to_length_ratio=0.5, max_stroke_width_to_length_ratio=20)
                    g.add(VGroup(ar, sans(lab, 20, ACCENT).next_to(ar, LEFT, buff=0.06)).set_opacity(aa))
            door.set_opacity(a)
            g[1].set_opacity(a)
            return g
        self.add(loupe5, d5, always_redraw(loupe5_extra), loupe5_lab)

        def you5():
            tt = t()
            a = window(tt, 39.0, 44.7, 0.4, 0.4)
            if a <= 0:
                return VGroup()
            k, c = cam5(tt)
            edge = c[1] + R_SGR / k
            p = np.array([0.0, edge + 0.02 - 0.25 * smooth((tt - 42.82) / 1.5), 0])
            g = VGroup(Dot(p, radius=0.03, color=IVORY), Circle(radius=0.13, color=IVORY, stroke_width=1.2).move_to(p),
                       DashedLine(p + np.array([0.12, -0.05, 0]), np.array([IC5[0] - IR5 + 0.05, IC5[1] + 0.35, 0]),
                                  dash_length=0.06, color=IVORY, stroke_width=1.2))
            g.set_opacity(a)
            return g
        self.add(always_redraw(you5))

        # bilah skala (adegan 4 dan 5)
        def scale_bar():
            tt = t()
            if 20.72 <= tt < 30.75:
                k, _ = cam4(tt)
                a = window(tt, 21.0, 30.6, 0.4, 0.4)
            elif 30.9 <= tt < 44.7:
                k, _ = cam5(tt)
                a = window(tt, 31.3, 44.6, 0.4, 0.4)
            else:
                return VGroup()
            L = nice_bar(k)
            w = L / k
            x0, y0 = -4.0, -4.15
            g = VGroup(Line([x0, y0, 0], [x0 + w, y0, 0], color=IVORY, stroke_width=2.5),
                       Line([x0, y0 - 0.07, 0], [x0, y0 + 0.07, 0], color=IVORY, stroke_width=2.5),
                       Line([x0 + w, y0 - 0.07, 0], [x0 + w, y0 + 0.07, 0], color=IVORY, stroke_width=2.5))
            lb = sans(fmt_km(L), 22).next_to([x0, y0, 0], UP, buff=0.1).align_to([x0, 0, 0], LEFT)
            nt = serif("ukuran sesuai skala", 24, MUTED, ITALIC).next_to([x0, y0, 0], DOWN, buff=0.12)
            nt.align_to([x0, 0, 0], LEFT)
            g.add(lb, nt)
            g.set_opacity(0.85 * a)
            return g
        self.add(always_redraw(scale_bar))

        # ============================================================ adegan 6: tidak ada jalan kembali
        q1 = serif("Di dalamnya?", 92).move_to([0, 1.3, 0])
        q2 = serif("belum ada yang tahu pasti.", 58, ACCENT, ITALIC).next_to(q1, DOWN, buff=0.25)
        timed(q1, 47.17, 50.6, rise=0.18)
        timed(q2, 49.7, 50.6, rise=0.12)
        sim = sans("SIMULASI  •  SUMBER: NASA, EHT", 20, MUTED).move_to([0, -7.25, 0])
        timed(sim, 45.0, 50.75, rise=0)

        # ============================================================ subtitle (lebih kecil, mudah diikuti)
        wq = list(WORDS)
        for lines, a, b in BLOCKS:
            rows = []
            for l in lines:
                tx = Text(l, font=SANS, weight=MEDIUM, font_size=32, color=IVORY)
                spans, j = [], 0
                for w in l.split():
                    w0, ts = wq.pop(0)
                    assert w0 == w, (w0, w)
                    spans.append((j, j + len(w), ts))
                    j += len(w)
                assert j == len(tx), l
                rows.append((tx, spans))
            g = VGroup(*[r[0] for r in rows]).arrange(DOWN, buff=0.17).move_to(DOWN * 5.65)
            times = sorted(ts for _, sp in rows for (_, _, ts) in sp)

            def sub_upd(mm, a=a, b=b, rows=rows, times=times):
                tt = t()
                vis = fade(tt, a, 0.15) * (1 - fade(tt, b - 0.12, 0.12))
                cur = max([x for x in times if x <= tt], default=None)
                for tx, spans in rows:
                    for (j0, j1, ts) in spans:
                        col = ACCENT if ts == cur else IVORY
                        op = vis * (1.0 if tt >= ts else 0.42)
                        for ch in tx[j0:j1]:
                            ch.set_fill(col, opacity=op)
            g.add_updater(sub_upd)
            self.add(g)
        assert not wq

        self.play(T.animate.set_value(DUR), run_time=DUR, rate_func=linear)
