# Naskah v3: Titik Ini Bumi (hasil dulu, lalu proses)

Menggantikan v1. Permintaan pemilik, 25 Des 2026:
- dibuka dengan video jadinya, dilanjutkan penjelasan rumus dan pembuatannya;
- layar tidak terlalu ramai;
- tempo lebih pelan supaya transisinya bisa dinikmati.

Narasi v3 (25 Des 2026, malam): nomor 1, 2, 3, dan 8 mengikuti koreksi pemilik; nomor 4-7 dibuat lebih santai. Gambar dan rumus tidak berubah. Jeda yang berlaku ada di brief rekam v3.

**Bagian A, hasil jadi:** adegan 1-3. **Bagian B, proses:** adegan 4-8.

| # | Narasi | Gambar | Rumus |
|---|---|---|---|
| 1 | Titik kecil ini adalah Bumi. Menurutmu, lebar Matahari itu berapa kalinya Bumi? | Titik Bumi di samping Matahari utuh yang terang (hero) | `? × Bumi = Matahari` |
| 2 | Jawabannya, seratus sembilan. Jadi kalau dihitung isinya, Matahari setara satu koma tiga juta Bumi. | Bumi berjajar, angka naik ke 109, lalu ±1,3 JUTA (VOLUME) | `109 × 109 × 109 ≈ 1,3 juta` |
| 3 | Nah, Matahari di layar ini bukan foto. Kamu mau tahu cara buatnya? Begini caranya. | Matahari utuh tanpa teks lain | tidak ada |
| 4 | Kita mulai dari ukurannya dulu. Di layar ini, lebar Bumi cuma sekitar sembilan piksel. Piksel itu titik-titik kecil yang menyusun gambar. Tinggal dikali seratus sembilan, ketemu deh lebar Mataharinya. | Titik Bumi diperbesar sampai kotak piksel kelihatan; garis ukur melebar | `8,6 px × 109,2 ≈ 940 px` |
| 5 | Habis itu, permukaannya. Kita sebar ribuan titik acak pakai kode, terus kita tarik garis batas di antaranya. Ini namanya tekstur prosedural, gambar yang dibuat pakai rumus. | Titik acak muncul, batas sel tumbuh, bola terisi pola | `pola = F₂ − F₁` |
| 6 | Tapi kalau cuma begitu, Mataharinya masih kelihatan datar. Makanya bagian tengah dibuat lebih terang, dan pinggirnya lebih gelap. Matahari yang asli juga kelihatan begitu. | Tepi menggelap, bola tampak bulat, korona menyala | `terang = 0,56 + 0,44 · μ^0,55` |
| 7 | Terakhir, kita buat bergerak. Satu detik saja butuh enam puluh gambar. Orang menyebutnya enam puluh FPS. Kalau sepuluh detik, ya enam ratus gambar. | Matahari diam, lalu frame berjajar seperti pita film dan mulai bergerak | `10 detik × 60 FPS = 600 gambar` |
| 8 | Sekarang, coba lihat lagi titik kecil yang tadi. Kita semua tinggal di situ. Kecil banget, ya? | Kembali ke gambar pembuka, kartu sumber | tidak ada |

## Transisi

| Setelah adegan | Gerak | Jeda narasi |
|---|---|---|
| 1 | Matahari bergerak pelan, kamera mendekat halus | 1,0 detik |
| 2 | Barisan Bumi tumbuh dari kiri ke kanan selama jeda | 2,0 detik |
| 3 | Lapisan Matahari terlepas satu per satu sampai tinggal titik Bumi | 1,5 detik |
| 4 | Garis ukur melengkung menjadi lingkaran Matahari | 3,0 detik |
| 5 | Pola abu-abu perlahan menghangat menjadi oranye | 2,5 detik |
| 6 | Rumus melingkari tepi, lalu larut menjadi korona | 1,5 detik |
| 7 | Pita film menyatu kembali menjadi Matahari utuh | 1,0 detik |

## Aturan supaya tenang

- **Satu adegan, satu rumus.** Rumus lama hilang sebelum yang baru masuk. Rumus redup di latar dihapus.
- Selain subtitle dan sumber, paling banyak satu label dan satu rumus di layar.
- Rumus tampil utuh minimal 3 detik.
- Selama transisi tidak ada teks baru; musik dan gambar yang bekerja.
- Semua teks penting di atas y 1250, antara x 50 dan 1000.

## Tempo (permintaan pemilik, 25 Des 2026)

Yang rumit diperlambat, yang mudah tidak. Krusial: volume (2), piksel dan skala (4), tekstur prosedural (5). Di titik krusial gambar **berhenti bergerak** selama jeda, supaya penonton hanya membaca satu hal. Jeda lengkap ada di brief rekam.

## Cek angka

- Matahari 940 px ÷ 109,18 = 8,6 px ("sekitar sembilan"). Final wajib memakai lebar 940 px saat skala ditampilkan. Selama kamera mendekat, Bumi dan Matahari diperbesar bersama supaya perbandingannya tetap.
- 109 = 1.392.700 km ÷ 12.756 km (khatulistiwa Bumi). Lebar Matahari, 109 kali, dan ±1,3 juta: https://scied.ucar.edu/sun
- 1,3 juta Bumi: https://science.nasa.gov/sun/facts
- 1,3 juta adalah perbandingan **volume**, bukan jumlah bola utuh yang muat.
- Rumus pola dan cahaya diambil dari `uji-hero-matahari-claude/sun.c`. Rumus cahaya adalah pendekatan untuk gambar, bukan data pengamatan.
- Label tetap: UKURAN SESUAI SKALA, JARAK TIDAK. WARNA DAN PERMUKAAN ILUSTRASI.
