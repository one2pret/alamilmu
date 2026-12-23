# Sampul galaksi Pos 1 · catatan untuk Muse

Standar lengkap: `panduan-render/SAMPUL.md`. Catatan ini hanya ulasan untuk episode ini.

`a-dinosaurus.png` (saran utama) dan `b-828000.png`. Kode: `render-claude/sampul_galaksi.py`.

1. **Uji potongan 3:4 dulu.** Grid profil bisa hanya menampilkan y 240-1680. Di sampul Muse, baris "TERAKHIR KALI" hilang sehingga hook-nya terputus. Semua teks penting harus ada di dalam batas itu.
2. **Satu pesan.** Sampul Muse memuat 3 pesan (hook, kecepatan, periode) ditambah label video. Pilih satu.
3. **Render latar bersih.** Jangan memakai frame video yang sudah berisi label dan subtitle.
4. **Gambar membuktikan kata.** "Di sini" menunjuk titik di orbit, dan "dinosaurus" punya siluet.
5. **Lihat di lebar 165 piksel.** Kalau tidak terbaca di ukuran itu, teksnya kurang besar.
6. Siluet dinosaurus digambar umum (pemakan daging kecil berkaki dua), bukan spesies tertentu.
