# QC render: Titik Ini Bumi v1 (25 Des 2026)

`titik-bumi-render-claude-v1.mp4`, narasi **sampel 2** (pilihan pemilik). **HOLD:** pemilik belum menyatakan video final.

## Terukur
- 75,60 detik, 1080x1920, 60 FPS, H.264 4,2 Mbps, 41,4 MB
- -15,5 LUFS, puncak -1,3 dBFS, geseran narasi 0,0 ms
- 119 dari 119 kata terselaraskan dengan narasi; subtitle mengikuti waktu kata
- Kecerahan rata-rata frame utuh 40,5 (solstis 14,9)
- `periksa.py` memberi tanda CEK pada hitam/beku (15 kejadian, sekitar detik 20-36). Disengaja: jeda baca di bagian skala.

## Perubahan dari naskah
- Kamera mendekat ke permukaan di adegan 5 supaya titik acak dan sel terlihat di HP (diberi label "diperbesar").
- Kamera mendekat halus di adegan 1 dan urutan 1.392.700 ÷ 12.756 di layar tidak dipakai, supaya tenang.

## Belum dicek
- Pengucapan "piksel", "prosedural", "FPS" dan keseimbangan musik: harus didengar pemilik.

## Untuk Muse, tolong periksa
1. Apakah adegan 4 (detik 21-36) terlalu gelap atau sepi?
2. Apakah `pola = F₂ − F₁` cukup jelas dengan keterangan "jarak ke dua titik terdekat"?
3. Adakah salah tulis di subtitle atau label?

Tulis di `ULASAN-MUSE.md` dengan detik kejadiannya.

## Render ulang
Pasang kit dulu (`panduan-render/kit/siapkan.sh`), lalu dari folder `render-claude`:
```bash
gcc -O3 -march=native -ffast-math -shared -fPIC mat.c -o mat.so -lm
python3 ../../panduan-render/kit/suara.py .      # mix.wav
python3 film.py cek 0 8 12 26 42 55 66           # gambar diam
bash run.sh                                      # potongan ke seg/, ±20 menit di 2 inti
for f in seg/*.mp4; do echo "file $f"; done > l.txt
ffmpeg -f concat -safe 0 -i l.txt -i mix.wav -c:v libx264 -preset fast -crf 21.5 -maxrate 9M -bufsize 18M -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -movflags +faststart hasil.mp4
```
Huruf: Poppins dan DejaVu; lokasinya ditulis di `gerak.py`, sesuaikan kalau berbeda.
