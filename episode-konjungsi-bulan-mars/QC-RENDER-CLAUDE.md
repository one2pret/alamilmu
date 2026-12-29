# QC render: Bulan dan Mars v1 (29 Des 2026)

- 57,60 detik, 3.456 frame, 1080x1920, 60 FPS. Narasi sampel 2 dari Muse, 114 kata terselaraskan.
- Permintaan pemilik: musik lebih kecil supaya tidak pecah di TikTok, dan pilihan musik lain. Musik sekarang 8 LU di bawah narasi (dulu 3,5), nada di bawah 120 Hz dibuang, dentuman diganti akor lembut.
- -16 LUFS, puncak -3 dBTP. Setelah ditiru kompres ulang (AAC 64 kbps, 44,1 kHz): piano -2,2, kalimba -1,5, gerhana v1 sebagai pembanding -0,8 dBTP.
- Dua musik asli buatan kode (`render-claude/bm/musik.py`), tanpa lagu orang lain.
- Letak Bulan, Mars, dan Jupiter di adegan 5 berskala sudut untuk Jakarta 30 Des pukul 01.00. Garis jarak di adegan 2 sesuai skala (1:370).
- Belum dicek telinga: pengucapan dan rasa musik (pemilik).

## Render ulang (dari `render-claude/`)
```bash
for m in mat mat2; do gcc -O3 -march=native -ffast-math -shared -fPIC $m.c -o $m.so -lm; done
(cd ger && python3 aset.py); python3 bm/aset.py
python3 bm/musik.py piano; python3 bm/musik.py kalimba
python3 bm/film.py cek 0 5.6 12 22 32 47
bash bm/run.sh
```
