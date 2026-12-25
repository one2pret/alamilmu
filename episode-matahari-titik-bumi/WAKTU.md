# Waktu Narasi: Titik Ini Bumi

Direkam Muse 25 Desember 2026 sesuai `BRIEF-REKAM-UNTUK-MUSE.md` v2.1.
Pemilik memilih dua versi untuk dibandingkan: Brave (utama di brief) dan
sampel 2 (suara rendah). Teks dan jeda sama persis; tidak dipercepat,
tidak dipotong. Narasi saja, tanpa musik dan efek suara.
WAV PCM 48 kHz mono + MP3 192 kbps untuk tiap versi.

Catatan ejaan TTS: "FPS" ditulis "ef pe es" pada teks yang dimasukkan
ke TTS supaya terbaca ef-pe-es. Teks naskah tidak berubah.

## Brave — total 70,86 detik

Berkas: `titik-bumi-narasi-brave.wav` (6.802.638 byte) dan
`titik-bumi-narasi-brave.mp3` (1.702.125 byte).
Loudness narasi mentah -23,8 LUFS, true peak -2,1 dBTP.

| Adegan | Mulai | Selesai |
|---|---:|---:|
| 1 | 0,00 | 4,64 |
| 2 | 5,64 | 12,58 |
| 3 | 14,58 | 18,58 |
| 4 | 20,08 | 31,16 |
| 5 | 34,16 | 44,72 |
| 6 | 47,22 | 53,74 |
| 7 | 55,24 | 64,78 |
| 8 | 65,78 | 70,86 |

Rincian potong dalam adegan: 2a 5,64-6,96, jeda 1,5, 2b 8,46-12,58;
4a 20,08-26,68, jeda 0,8, 4b 27,48-31,16;
5a 34,16-39,48, jeda 0,8, 5b 40,28-44,72;
7a 55,24-61,24, jeda 0,7, 7b 61,94-64,78.
Jeda antaradegan: setelah 1 = 1,0; setelah 2 = 2,0; setelah 3 = 1,5;
setelah 4 = 3,0; setelah 5 = 2,5; setelah 6 = 1,5; setelah 7 = 1,0 detik.

## Sampel 2 — total 74,26 detik

Berkas: `titik-bumi-narasi-sampel2.wav` (7.129.038 byte) dan
`titik-bumi-narasi-sampel2.mp3` (1.783.917 byte).
Loudness narasi mentah -22,1 LUFS, true peak -1,1 dBTP.
Lebih panjang 3,40 detik dari Brave karena suara ini memang lebih
lambat; tempo tidak diubah. Di luar perkiraan brief 64-72 detik.

| Adegan | Mulai | Selesai |
|---|---:|---:|
| 1 | 0,00 | 5,36 |
| 2 | 6,36 | 13,70 |
| 3 | 15,70 | 19,74 |
| 4 | 21,24 | 33,36 |
| 5 | 36,36 | 47,28 |
| 6 | 49,78 | 56,58 |
| 7 | 58,08 | 68,14 |
| 8 | 69,14 | 74,26 |

Rincian potong dalam adegan: 2a 6,36-7,84, jeda 1,5, 2b 9,34-13,70;
4a 21,24-28,28, jeda 0,8, 4b 29,08-33,36;
5a 36,36-42,12, jeda 0,8, 5b 42,92-47,28;
7a 58,08-64,24, jeda 0,7, 7b 64,94-68,14.
Jeda antaradegan sama persis dengan Brave.

## Cek

- Transkrip ulang Whisper tiny kedua versi cocok kata per kata dengan
  naskah. Salah dengar model kecil pada angka ("sebilah/sebilan",
  "nampuluh") dan "skala" adalah artefak model, bukan bukti salah
  ucap; teks yang dimasukkan ke TTS persis naskah: seratus sembilan
  (dua kali), satu koma tiga juta, sembilan piksel, enam puluh gambar,
  enam ratus gambar.
- "FPS" terdengar sebagai ef-pe-es pada transkrip Brave ("FPS") dan
  mendekati itu pada sampel 2. Pelafalan "piksel", "prosedural", dan
  "FPS" tetap UNVERIFIED sampai didengar pemilik.
- Tidak ada kata terpotong di awal atau akhir (silence-detect).
- Muse tidak merender video; render bagian Claude.
- Publikasi HOLD sampai pemilik menonton, mendengar, dan memilih suara.
