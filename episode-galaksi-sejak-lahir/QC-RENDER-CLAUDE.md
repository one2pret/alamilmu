# QC Render Claude v1: Sejak lahir, berapa km?

Tanggal: 31 Des 2026. File: `sejak-lahir-v1.mp4`. Status: **HOLD** sampai pemilik menonton dan mendengar.

| Item | Hasil |
|---|---|
| Ukuran, fps | 1080×1920, 60 fps, 780 frame |
| Durasi | 13,0 detik |
| Video | H.264, setelan 8,5 Mbps; file 14,3 MB |
| Audio | AAC 192 kbps, musik sintesis saja, -16,2 LUFS, puncak -8,8 dBFS |
| Frame hitam / beku | tidak ada (dicek per frame, cek visual 7 titik waktu) |
| Angka di layar | dicek terhadap hitungan di NASKAH.md (umur 1, 8, 22, 25) |

## Beda dari standar

- **Font**: Instrument Serif dan Anton tidak terpasang di lingkungan render ini. Label kecepatan memakai DejaVu Serif, teks lain dan sampul memakai Inter. Bila perlu persis gaya C, render ulang setelah `panduan-render/kit/siapkan.sh` dijalankan.
- **Mesin**: Pillow, bukan cairocffi seperti Pos 1 (cairocffi tidak terpasang). Galaksi tetap dari `eng.c` Pos 1.
- **Tanpa narasi**: mengikuti reel referensi (teks + musik). Kalau mau suara, tambahkan satu kalimat Brave/Muse di detik 0–2,4.

## Fisika di gambar

- Jalur emas jauh diperbesar: dalam 25 tahun Matahari menempuh ±181 miliar km, sangat kecil dibanding keliling orbitnya; labelnya tertulis di layar.
- Arah gerak Matahari searah putaran galaksi; lengan spiral dari mesin Pos 1 yang sudah dibetulkan arahnya.
