# Kode render "Sejak lahir, berapa km?"

Galaksi memakai mesin partikel episode galaksi Pos 1 (`episode-galaksi-pos1/render-claude/eng.c`). Teks digambar dengan Pillow.

```bash
cd episode-galaksi-sejak-lahir/kode
gcc -O3 -march=native -ffast-math -shared -fPIC ../../episode-galaksi-pos1/render-claude/eng.c -o eng.so -lm
python3 sejak_lahir.py s 0.5 7.6 12      # cek frame -> s_*.jpg
python3 sejak_lahir.py v video.mp4       # 13 detik, 1080x1920, 60 fps, tanpa audio (±3,5 menit)
python3 sampul.py                        # sampul.png
```

Butuh: numpy, Pillow, ffmpeg, gcc, font Inter dan DejaVu Serif. Musik: akor sintesis pelan dibuat dengan numpy, lalu digabung dengan `loudnorm=I=-16`.
