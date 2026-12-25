# Naskah: Titik Ini Bumi (proses pembuatan)

Konsep disetujui pemilik 25 Des 2026, dengan permintaan: bahasa mudah dicerna, istilah teknis tetap ada. Teks di bawah adalah versi yang sudah disederhanakan; pemilik belum mendengar rekamannya.

Ide: penonton melihat animasinya dibangun langkah demi langkah, dari satu titik Bumi sampai Matahari utuh. Tiap istilah teknis langsung dijelaskan dalam kalimat yang sama atau sesudahnya.

| # | Narasi | Gambar | Teks di layar |
|---|---|---|---|
| 1 | Titik kecil ini Bumi. Menurutmu, lebar Matahari sama dengan berapa Bumi? | Frame 0: titik Bumi dengan lingkaran penanda, siluet Matahari samar | TITIK INI BUMI |
| 2 | Di layar ini, lebar Bumi cuma sekitar sembilan piksel. Piksel itu titik-titik kecil penyusun gambar. Supaya skalanya benar, lebar Matahari harus lebih dari sembilan ratus piksel. | Perbesar titik sampai kotak piksel kelihatan, lalu garis ukur melebar | LANGKAH 1: SKALA; BUMI ±9 px; MATAHARI 940 px |
| 3 | Permukaannya bukan foto. Polanya dihitung dengan kode. Istilahnya, tekstur prosedural: gambar yang dibuat dari rumus. | Bola polos, lalu pola sel, warna, tepi gelap, korona, satu lapis demi satu lapis | LANGKAH 2: TEKSTUR PROSEDURAL |
| 4 | Sekarang kita uji. Jajarkan Bumi satu per satu. Ternyata, butuh seratus sembilan. | Bumi berjajar, angka naik 1 sampai 109 | LANGKAH 3: UJI; 109 BUMI |
| 5 | Itu baru lebarnya. Kalau isinya, Matahari setara satu koma tiga juta Bumi. | Matahari terisi titik-titik biru (perwakilan, bukan 1,3 juta titik) | ±1,3 JUTA BUMI (VOLUME) |
| 6 | Sepuluh detik animasi seperti ini butuh enam ratus gambar. Itulah enam puluh FPS: enam puluh gambar tiap detik. Jadi, tebakanmu tadi berapa? | Deretan frame berjalan, lalu kartu data dan sumber | 10 DETIK × 60 FPS = 600 GAMBAR; 1080 × 1920; SUMBER: NASA, UCAR |

## Cek angka

- Skala: Matahari 940 px ÷ 109,2 = 8,6 px, dibulatkan "sekitar sembilan". Final wajib memakai lebar Matahari 940 px; kalau diubah, adegan 2 ikut berubah.
- 109 kali lebar Bumi dan ±1,3 juta volume Bumi: https://scied.ucar.edu/sun
- 1,3 juta Bumi: https://science.nasa.gov/sun/facts
- 1,3 juta adalah perbandingan **volume**. Bola utuh yang ditumpuk menyisakan celah, jadi jangan ditulis "muat 1,3 juta bola Bumi".
- 10 detik × 60 = 600 gambar. Durasi video final diukur sendiri dan dilaporkan setelah render.

## Aturan gambar

- Semua teks penting di atas y 1250, antara x 50 dan 1000 (`panduan-render/PANDUAN.md`). Ini memperbaiki kesalahan versi uji.
- Matahari boleh melewati zona gambar kit, karena ukurannya mengikuti skala. Subtitle diberi latar gelap.
- Label tetap: UKURAN SESUAI SKALA, JARAK TIDAK. WARNA DAN PERMUKAAN ILUSTRASI.
- Bintik Matahari dan korona versi uji diperbaiki dulu.

## Ornamen rumus (permintaan pemilik, 25 Des 2026)

Rumus tampil sebagai gerak dan transisi, bukan hiasan acak: semuanya rumus yang benar-benar dipakai atau bisa dihitung ulang. Narasi tidak berubah.

| Adegan | Rumus di layar | Gerak | Transisi ke adegan berikutnya |
|---|---|---|---|
| 1 | `? × Bumi = Matahari` | Tanda tanya berdenyut di samping titik Bumi | Tanda tanya pecah menjadi kotak piksel |
| 2 | `940 px ÷ 109,2 ≈ 8,6 px` | Angka tertulis satu per satu mengikuti garis ukur | Garis ukur melengkung menjadi tepi Matahari |
| 3 | `terang = 0,56 + 0,44 · μ^0,55` dan `pola = F₂ − F₁` | Rumus melingkar mengikuti tepi Matahari; saat menyentuh permukaan, lapisannya muncul | Huruf rumus terurai menjadi butiran, lalu menjadi Bumi pertama |
| 4 | `1.392.700 km ÷ 12.756 km ≈ 109` | Penghitung naik bersama barisan Bumi | Angka 109 membesar ke tengah |
| 5 | `109 × 109 × 109 ≈ 1,3 juta` | Satu baris menjadi bidang, lalu bola | Titik biru menyusut menjadi deretan frame |
| 6 | `10 detik × 60 FPS = 600 gambar` | Frame berjalan seperti pita film | Kembali ke satu titik Bumi (loop) |

- Satu rumus utama per adegan yang harus terbaca, minimal 1,5 detik diam. Yang lain redup (±20-30%) di latar.
- Rumus tidak menutupi subtitle, titik Bumi, atau angka utama, dan tetap di atas y 1250.
- Rumus adegan 3 diambil dari `uji-hero-matahari-claude/sun.c` (penggelapan tepi dan pola sel). Kalau kodenya diubah, rumusnya ikut diubah.
- Diameter 12.756 km adalah diameter khatulistiwa Bumi.
