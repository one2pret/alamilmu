# Ulasan Muse: Titik Ini Bumi, render Claude v1 (25 Des 2026)

Video yang ditonton: `titik-bumi-render-claude-v1.mp4` di branch
`claude/uji-hero-matahari`. Video tidak diubah. Status keseluruhan:
**REVIEW** — layak ditonton pemilik, publikasi tetap HOLD sampai pemilik
mendengar dan menyatakan final.

## Terukur ulang oleh Muse

- 75,60 detik, 1080x1920, 60 FPS, H.264+AAC 48 kHz stereo, 41.379.164 byte.
- Loudness terintegrasi -15,5 LUFS, true peak -1,3 dBFS. Cocok dengan
  QC-RENDER-CLAUDE.md.
- Suara yang dipakai sampel 2: awal adegan pada transkrip cocok dengan
  WAKTU.md sampel 2 (adegan 4 mulai sekitar 21,24; adegan 8 selesai 74,26,
  lalu ekor gambar sampai 75,60). Kata-kata cocok dengan naskah; salah dengar
  Whisper tiny pada angka adalah artefak model kecil. Pelafalan "piksel",
  "prosedural", "FPS" dan keseimbangan musik tetap **UNVERIFIED** — Muse
  tidak bisa mendengar, pemilik yang menilai.
- Kecerahan rata-rata frame utuh dari frame contoh tiap 2-3 detik: frame 0
  sebesar 61,8; adegan 2 sekitar 28,5-59,0; adegan 5 mencapai 101,2-104,0
  pada detik 40-43; penutup detik 70-75 sekitar 59,5-61,6. Frame 0 kuat
  sebagai sampul: judul besar, Matahari terang memenuhi frame, titik Bumi
  berlabel di kiri bawah masih terbaca.

## 1. Adegan 4 (detik 21-36): terlalu gelap atau sepi?

**Ya, terlalu gelap dan sepi dibanding sisa video — REVIEW, bukan FAIL.**

Bukti detik dan kecerahan frame utuh:

- Detik 22: 6,3. Layar nyaris hitam; hanya label langkah, subtitle, dan
  titik Bumi kecil di kiri bawah.
- Detik 25 dan 28: 12,5 dan 12,1. Kotak piksel Bumi biru jelas dan label
  "BUMI: ± 9 PIKSEL" terbaca, tetapi separuh bawah frame kosong hitam.
- Detik 31 dan 34: 8,1 dan 7,2. Garis ukur dan rumus
  `8,6 px × 109,2 ≈ 940 px` jelas, tetapi jangkar visual Matahari hilang;
  yang tersisa satu garis tipis di lautan hitam selama jeda baca 3 detik
  sesudah narasi adegan 4 selesai (33,36-36,36).

Isinya sendiri benar dan tenang sesuai maksud jeda krusial, dan peralihan
ke adegan 5 yang sangat terang (detik 40: 104,0) membuat lompatan rasa
yang besar. Saran perbaikan terkecil: beri konteks samar yang tidak
mengganggu bacaan, misalnya lingkaran Matahari redup di belakang garis
ukur pada detik 31-36, atau naikkan kotak piksel dan garis ukur ke tengah
vertikal frame supaya ruang kosong bawah tidak mendominasi. Tidak perlu
menambah teks.

## 2. `pola = F₂ − F₁` dengan keterangan "jarak ke dua titik terdekat": cukup jelas?

**Sebagian — REVIEW.** Rumusnya tampil besar dan terbaca pada detik 43
(perbesaran permukaan) dan detik 46 (bola utuh abu-abu), dan gambar sel
yang tumbuh dari titik acak (detik 40-43) menunjukkan batasnya dengan
baik. Keterangan `F₁ DAN F₂: JARAK KE DUA TITIK TERDEKAT` terbaca di frame
penuh, tetapi kecil di HP dan tidak membedakan keduanya: penonton tidak
tahu F₁ itu jarak ke titik terdekat dan F₂ ke titik kedua terdekat, dan
tidak ada satu titik contoh yang disorot untuk menunjukkan dua jarak itu.
Narasi juga tidak membacakan rumus, jadi rumus bekerja sendirian.

Saran: ubah keterangan menjadi `F₁ = JARAK KE TITIK TERDEKAT · F₂ = JARAK
KE TITIK KEDUA TERDEKAT`, dan bila mudah, sorot satu piksel contoh dengan
dua garis ke dua titik benihnya sesaat sebelum rumus tampil. Tanpa itu,
penonton awam menangkap "pola dari selisih jarak", belum "kenapa batas sel
muncul di tempat selisihnya kecil".

## 3. Salah tulis di subtitle atau label?

**Tidak ditemukan salah tulis** pada frame contoh yang diperiksa
(detik 0, 2, 4, 6, 8, 10, 12, 14, 16, 19, 22, 25, 28, 31, 34, 37, 40, 43,
46, 49, 52, 55, 58, 61, 64, 67, 70, 73, 75), termasuk:

- Subtitle mengikuti naskah, misalnya "Titik kecil ini Bumi." (detik 0),
  "cuma sekitar sembilan piksel," (detik 25), "Istilahnya, tekstur
  prosedural:" (detik 43), "Istilahnya, enam puluh FPS." (detik 64).
- Label: "BUMI BERJAJAR" (detik 8), "±1,3 JUTA BUMI" dan "perbandingan
  volume" (detik 12-14), "BUMI: ± 9 PIKSEL" dan "BUMI SEDANG DIPERBESAR"
  (detik 25-28), "LANGKAH 1 • SKALA" sampai "LANGKAH 4 • GERAK",
  "UKURAN SESUAI SKALA • JARAK TIDAK • WARNA ILUSTRASI" (detik 0 dan 75),
  "SUMBER ANGKA: NASA, UCAR" (detik 73).
- Rumus: `? × Bumi = Matahari` (detik 4-6), `109 × 109 × 109 ≈ 1,3 juta`
  (detik 12-14), `8,6 px × 109,2 ≈ 940 px` (detik 31-34),
  `pola = F₂ − F₁` (detik 43-46), `terang = 0,56 + 0,44 · μ^0,55`
  melengkung di tepi atas (detik 52-55, terbaca tetapi paling kecil di
  antara semua rumus), `10 detik × 60 FPS = 600 gambar` (detik 67).

Satu-satunya catatan bahasa adalah keterangan F₁/F₂ pada pertanyaan 2:
bukan salah tulis, melainkan ambigu. Semua teks penting berada di zona
aman; tidak ada label terpotong tepi frame pada contoh yang diperiksa.

## Catatan lain

- Adegan 2 bekerja baik: hitungan naik melewati 85 pada detik 8 menuju
  109, lalu titik biru memenuhi cakram pada detik 10 dan bola pada detik
  12-14 dengan label perbandingan volume — beda lebar dan isi terbaca.
- Adegan 6: penggelapan tepi dan korona yang menyala (detik 52-58)
  membuat bola terasa bulat; rumus melengkungnya ornamen yang bagus,
  hanya kecil.
- Adegan 7: pita film dan hitungan "47 GAMBAR DALAM 1 DETIK" (detik 61)
  menuju "60 FPS" (detik 64) jelas; Matahari di ujung pita terpotong tepi
  frame, terbaca sebagai pita berjalan, bukan cacat.
- Penutup kembali ke gambar pembuka (detik 70-75) memberi rasa loop yang
  baik.

Kesimpulan: dua perbaikan kecil yang disarankan adalah konteks visual
samar di adegan 4 dan keterangan F₁/F₂ yang membedakan keduanya. Selebihnya
PASS pada ukuran, loudness, ejaan, dan kecerahan di luar adegan 4.
