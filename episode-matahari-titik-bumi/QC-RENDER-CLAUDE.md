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

---

# v2 (25 Des 2026, sore): menanggapi `ULASAN-MUSE.md`

`titik-bumi-render-claude-v2.mp4`. Kedua saran Muse diterima. **Tetap HOLD** sampai pemilik menyetujui.

1. **Adegan 4 terlalu gelap:** Matahari redup sekarang ada di belakang kotak piksel dan garis ukur. Kecerahan (cara ukur Claude): detik 25 = 19,5, detik 28 = 19,3, detik 31 = 20,6, detik 34 = 20,5; ukuran Muse di v1 7,2-12,5. Detik 21-22 sengaja tetap gelap (6,2): hanya titik Bumi.
2. **F₁/F₂ ambigu:** keterangan dibedakan, dan satu titik contoh disorot dengan dua garis (detik 42-44). Dua titik terdekatnya dihitung dari pola yang sama; jarak di layar selisih di bawah 8% dari nilai F₁ dan F₂ di kode.
3. **Cacat v1 yang belum tercatat:** sudut hitam bertepi oranye di atas layar saat permukaan diperbesar (sekitar detik 38-45). Sudah hilang.

Terukur: 75,60 detik, 1080x1920, 60 FPS, 40,0 MB, -15,5 LUFS, puncak -1,4 dBFS, geseran narasi 0,0 ms. Hitam/beku 13 kejadian, disengaja. Narasi tidak berubah; dua bunyi klik ditambah dan dua efek digeser.

Sampul: `sampul/sampul.png`, ukuran Bumi 15,5 px terhadap Matahari 1.692 px (sesuai skala). Caption: `UNGGAH.md`.

Belum dicek: pengucapan dan keseimbangan musik (pemilik).

---

# v3 (26 Des 2026): narasi baru

`titik-bumi-render-claude-v3.mp4`, narasi `titik-bumi-narasi-v3-sampel2.wav`. Disetujui pemilik 26 Des.

- 89,00 detik, 1080x1920, 60 FPS, 41,6 MB, -15,5 LUFS, puncak -1,5 dBFS, geseran narasi 0,0 ms; 158 kata terselaraskan.
- Semua gerak dipetakan ulang ke waktu kata (`PETA` di `film.py`). Hitam/beku 21 kejadian, jeda baca yang disengaja.
- Adegan 8: Matahari meredup pada "Kita semua tinggal di situ".
- Titik contoh F1/F2 dipilih ulang; selisih jarak di layar terhadap nilai kode sekitar 1-2%.

Teaser: 10,00 detik, 12,0 MB, -15,5 LUFS. Hitungan berhenti di 46 supaya jawaban tidak bocor. Kode `render-claude/teaser.py` (butuh `film.py`; rakit suara dari `teaser/naskah.json` dengan potongan narasi v3 detik 0-5,9 sebagai `narasi.wav`).

---

# v4 (26 Des 2026): lanjutan teaser

- Pembuka A (pilihan pemilik) disambung ke narasi v3; volume pembuka diturunkan 0,9 dB supaya sama.
- Kamera mulai dari Bumi lalu mundur; label "BAGIAN 2, JAWABANNYA"; hitungan berhenti sejenak di 46 seperti teaser, lalu lanjut ke 109.
- Penutup: kamera kembali ke Bumi dan menyambung ke awal.
- Terukur: 91,40 detik, 5.484 frame, 42,6 MB, -15,5 LUFS, puncak -1,5 dBFS. Hitam/beku 17 kejadian, jeda baca yang disengaja.
- Hanya detik 0-14,5 dan 82,5-91,4 yang dirender ulang; sisanya potongan v3.
