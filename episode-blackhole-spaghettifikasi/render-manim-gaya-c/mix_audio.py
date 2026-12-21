"""Suara latar buatan sendiri (tanpa musik pihak lain) + campur dengan narasi Brave.

python3 mix_audio.py <narasi.wav> <keluaran_bed.wav>
Lalu: ffmpeg loudnorm dua tahap ke -16 LUFS (lihat README).
"""
import sys, wave
import numpy as np

SR = 48000
DUR = 51.46
t = np.arange(int(SR * DUR)) / SR
rng = np.random.default_rng(3)


def sm(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def env(points):
    xs, ys = zip(*points)
    return np.interp(t, xs, ys)


# dengung rendah: naik saat mendekat, hampir hening di "hampir nol", sama di awal dan akhir (loop)
level = env([(0, 0.35), (4.9, 0.45), (12.4, 0.6), (15, 0.5), (20.7, 0.6), (26.5, 0.95), (29.5, 1.0),
             (30.4, 0.7), (36, 0.55), (39.5, 0.35), (40.2, 0.05), (42.3, 0.05), (42.9, 0.3),
             (44.6, 0.45), (48, 0.4), (50.5, 0.38), (51.46, 0.35)])
f0 = 49.0
drone = (np.sin(2 * np.pi * f0 * t) + 0.6 * np.sin(2 * np.pi * 1.5 * f0 * t + 0.3)
         + 0.25 * np.sin(2 * np.pi * 2 * f0 * t * (1 + 0.0005 * np.sin(t)))) * level


def noise_band(lo_len, hi_len):
    n = rng.standard_normal(len(t))
    a = np.convolve(n, np.ones(lo_len) / lo_len, "same")
    return a - np.convolve(a, np.ones(hi_len) / hi_len, "same")


nf = noise_band(40, 400)
# desis regangan (adegan 2) dan saat tubuh terurai (adegan 4)
hiss = nf * (env([(8.0, 0), (9.5, 0.6), (10.4, 0.2), (11.0, 0)]) +
             env([(26.4, 0), (27.6, 1.0), (29.4, 0.8), (30.4, 0)])) * 6
# ombak sangat pelan (adegan 3)
wave_n = noise_band(300, 4000) * env([(12.6, 0), (14, 0.9), (18.5, 0.9), (19.6, 0)]) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.25 * t)) * 10
# nada hangat saat "masuk utuh"
warm = (np.sin(2 * np.pi * 220 * t) + 0.5 * np.sin(2 * np.pi * 330 * t)) * env([(42.7, 0), (43.3, 0.35), (44.6, 0.2), (45.4, 0)])
# ketukan lembut saat label muncul
hit = np.zeros_like(t)
for t0 in (11.22, 22.16, 25.12, 33.73, 36.18, 47.17):
    m = t >= t0
    x = t[m] - t0
    hit[m] += np.sin(2 * np.pi * 140 * x) * np.exp(-x * 9) * 0.8
# nada tipis di akhir yang menyambung ke awal
tail = np.sin(2 * np.pi * 880 * t) * env([(50.2, 0), (50.9, 0.08), (51.46, 0.0)])

y = 0.12 * drone + 0.10 * hiss + 0.05 * wave_n + 0.08 * warm + 0.15 * hit + tail
y = np.clip(y, -1, 1)
with wave.open(sys.argv[2], "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(SR)
    w.writeframes((y * 32767).astype("<i2").tobytes())
