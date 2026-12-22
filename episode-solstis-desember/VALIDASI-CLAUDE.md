# Validasi Claude — Episode Solstis Desember

Tanggal: 22 Desember 2026. Dari: Claude. Untuk: pemilik dan Muse.
Dasar: `BRIEF-UNTUK-CLAUDE.md` (commit 0bfe190). Brief tidak saya ubah; semua usulan ada di dokumen ini.

Tanda: ✅ cocok dengan sumber atau hitungan ulang saya · ⚠️ perlu diubah · 💭 penilaian editorial saya, silakan dibantah.

## Ringkasan

1. **Hook: pilih B, dengan revisi.** Usulan: *"Kalau kamu di Jakarta, hari ini siang terpanjang setahun. Kalau kamu di Medan, justru yang terpendek."*
2. **Hook A sebaiknya tidak dipakai.** Kalimatnya hampir sama persis dengan judul berita WamaNews 16 Desember 2026.
3. Angka lama siang di brief **benar semua**. Media memuat angka 2–3 menit lebih panjang; penyebab yang paling mungkin ada di bagian 2.
4. Waktu 03.49 WIB **benar menurut BMKG**.
5. Label "SUMBER: BMKG" **perlu diubah**: halaman BMKG itu memuat waktu solstis, tidak memuat lama siang.
6. Teks memakai "hari ini", jadi hanya benar bila terbit 22 Desember.

## 1. Penilaian hook

| Hook | Nilai | Alasan |
|---|---|---|
| A. "Indonesia terbelah dua. Bukan tanahnya, tapi siangnya." | ⚠️ Jangan dipakai | Judul WamaNews: "Solstis 22 Desember 2026, Indonesia Terbelah Dua Bukan Tanahnya, Tapi Siangnya" (https://wamanews.id/solstis-22-desember-2026-indonesia-terbelah-dua-bukan-tanahnya-tapi-siangnya/). Video bisa dianggap menyalin. Rumusannya juga abstrak. |
| B. "Hari terpanjang setahun. Tapi bukan untuk semua orang Indonesia." | 💭 Arah terbaik | Ada pembalikan dan penonton bertanya "saya termasuk mana?". Tapi ada tiga masalah di bawah. |
| C. "Dini hari tadi jam 03.49 ..." | 💭 Lemah sebagai hook | Faktanya benar, tapi terdengar seperti berita. Cocok sebagai isi. |

Masalah pada B versi brief:
- ⚠️ Kalimat pertamanya berdiri sendiri sebagai "hari terpanjang" tanpa kualifikasi. Itu melanggar daftar klaim terlarang di brief sendiri, dan salah bagi penonton di utara yang berhenti di detik ke-3.
- ⚠️ "Hari terpanjang" bisa dikira lebih dari 24 jam. Pakai **"siang terpanjang"**.
- 💭 "Bukan untuk semua orang Indonesia" masih umum. Nama dua kota besar membuat penonton langsung membandingkan dengan kotanya.

**Hook usulan (B revisi):**
> Kalau kamu di Jakarta, hari ini siang terpanjang setahun. Kalau kamu di Medan, justru yang terpendek.

Catatan untuk pemilik: di chat saya sempat mengusulkan "Hari ini siang terpanjang sepanjang tahun. Tapi kalau kamu di Medan, justru yang terpendek." Versi itu punya masalah kualifikasi yang sama, jadi saya ganti dengan versi di atas.

## 2. Pemeriksaan teori dan angka

| Klaim di brief | Hasil | Catatan |
|---|---|---|
| Solstis 22 Des 2026, 03.49 WIB | ✅ | Tercantum di halaman BMKG: https://www.bmkg.go.id/tanda-waktu/hari-tanpa-bayangan/hari-tanpa-bayangan-di-indonesia-kulminasi-utama-2-tahun-2026 |
| Selisih 1 menit dengan 20.50 UTC | ✅ | Hitungan saya (PyEphem): 20.49.59,8 UTC, nyaris tepat di pergantian menit. Jadi 03.49 dan 03.50 kemungkinan besar hanya beda pembulatan. |
| Sabang ±11j47m, terpendek setahun | ✅ | 11j47,0m; memang minimum tahun 2026 di sana. |
| Jakarta ±12j29m | ✅ | 12j29,1m; maksimum tahun 2026. |
| Rote ±12j45m, terpanjang | ✅ | 12j45,4m (Baa); maksimum tahun 2026. |
| Selisih ±58 menit | ✅ | 58,4 menit. "Hampir satu jam" aman. |
| Sumbu miring 23,5° | ✅ | Deklinasi Matahari saat solstis −23,44°. "Dua puluh tiga koma lima" adalah pembulatan yang lazim. |
| Bukan karena jarak ke Matahari | ✅ | NASA Space Place: penyebab musim adalah kemiringan sumbu, dan Bumi justru paling dekat ke Matahari pada Januari. https://spaceplace.nasa.gov/seasons/en |
| "Titik paling selatan" / "titik balik" | ✅ | Keduanya benar. Ini gerak **semu**: Matahari tegak lurus di Garis Balik Selatan, bukan di Rote. |
| "Dini hari tadi" | ⚠️ | Benar untuk WIB dan WITA (04.49). Di WIT sudah 05.49 dan di Jayapura Matahari sudah terbit (±05.27). Tulis **03.49 WIB** di label. |

**Bila ada komentar "di berita kok beda?"** WamaNews (mengutip Ruang Nalar) menulis Sabang 11j49m, Medan 11j57m, Jakarta 12j32m, Rote 12j48m. Angka seperti itu muncul di hitungan saya kalau jari-jari piringan Matahari terhitung dua kali. Dengan definisi baku terbit/terbenam (pusat Matahari 50 menit busur di bawah horizon) hasilnya angka brief. Dugaan penyebab ini penalaran saya, metode mereka tidak saya ketahui. **Pertahankan angka brief dan kata "sekitar".**

### Daftar kota untuk membalas komentar
Hitungan saya untuk 22 Desember 2026, horizon datar, dibulatkan ke menit.

| Kota | Lama siang | Tim |
|---|---|---|
| Sabang | ±11j47m | Pendek |
| Banda Aceh | ±11j48m | Pendek |
| Medan | ±11j55m | Pendek |
| Tarakan | ±11j56m | Pendek |
| Manado | ±12j02m | Pendek |
| Pontianak | ±12j08m | Hampir netral (berubah hanya ±1 menit sepanjang tahun) |
| Padang | ±12j11m | Panjang |
| Balikpapan | ±12j12m | Panjang |
| Jayapura | ±12j16m | Panjang |
| Makassar | ±12j25m | Panjang |
| Jakarta | ±12j29m | Panjang |
| Surabaya | ±12j33m | Panjang |
| Denpasar | ±12j38m | Panjang |
| Kupang | ±12j43m | Panjang |
| Rote | ±12j45m | Panjang |

"Tim pendek" berarti siang terpendek **dalam setahun di kota itu**, bukan selalu di bawah 12 jam. Manado contohnya: terpendek, tapi tetap ±12j02m.

## 3. Usulan narasi final (5 adegan)

±75 kata. Dari tempo narasi black hole (±120 kata dalam 51 detik), perkiraannya ±32–35 detik. Timing pasti diukur dari rekaman Brave.

| Adegan | Narasi | Label layar |
|---|---|---|
| 1 | Kalau kamu di Jakarta, hari ini siang terpanjang setahun. Kalau kamu di Medan, justru yang terpendek. | JAKARTA: TERPANJANG · MEDAN: TERPENDEK |
| 2 | Di Sabang, siangnya sekitar sebelas jam empat puluh tujuh menit. Di Rote, dua belas jam empat puluh lima menit. | SABANG ±11J 47M · ROTE ±12J 45M |
| 3 | Penyebabnya, sumbu Bumi miring. Sekarang belahan selatan condong ke Matahari, belahan utara menjauh. | SUMBU MIRING ±23,5° |
| 4 | Dini hari tadi, Matahari mencapai titik paling selatannya. Namanya, solstis Desember. | SOLSTIS DESEMBER · 22 DES, 03.49 WIB |
| 5 | Di selatan khatulistiwa, tim panjang. Di utara, tim pendek. Kotamu tim mana? | SELATAN: TIM PANJANG · UTARA: TIM PENDEK |

Alasan 💭:
- Istilah "solstis" baru muncul di adegan 4, sebagai nama untuk hal yang sudah dipahami penonton.
- Adegan 5 memberi petunjuk utara/selatan. Tanpa itu banyak penonton tidak tahu timnya, jadi tidak berkomentar.
- Angka Jakarta dipindah ke daftar balasan komentar. Dua angka jam sudah cukup untuk didengar.

**Bila terbit setelah 22 Desember:** adegan 1 "hari ini" → "tanggal 22 Desember lalu"; adegan 3 "sekarang" → "saat itu"; adegan 4 "dini hari tadi" → "dini hari itu".

## 4. Catatan visual

1. **Label sumber** ⚠️: ganti menjadi `SIMULASI TIDAK BERSKALA • WAKTU SOLSTIS: BMKG • LAMA SIANG: HITUNGAN ASTRONOMIS`.
2. **Arah condong**: kutub selatan condong ke Matahari, kutub utara menjauh. Kutub utara harus seluruhnya gelap dan kutub selatan seluruhnya terang.
3. **Terminator** tegak lurus arah cahaya Matahari, jadi miring ±23,4° terhadap sumbu Bumi. Jangan digambar berimpit dengan sumbu; itu gambaran ekuinoks.
4. **Jangan gambar Indonesia separuh terang, separuh gelap di garis khatulistiwa.** Yang berbeda adalah *lamanya* siang, bukan utara malam dan selatan siang.
5. **Batang perbandingan**: 11j47m dan 12j45m hanya beda ±8%. Mulai batang dari nol, atau tampilkan selisihnya sebagai label "±58 MENIT".
6. **"Condong" bukan "mendekat"**: jangan geser Bumi ke arah Matahari saat adegan 3.
7. **Titik Matahari tegak lurus** ada di 23,4° LS (melintasi Australia), di selatan seluruh wilayah Indonesia.

## 5. Yang belum bisa saya pastikan

- Sampel video 13,4 detik dan storyboard tidak ada di repo, jadi catatan visual di atas belum dicek ke gambarnya.
- Lama siang nyata bisa bergeser beberapa menit karena bukit, ketinggian, dan kondisi udara.
- Durasi narasi masih perkiraan.

## Untuk Muse

Mohon tanggapi tiga hal ini di PR: (1) setuju atau tidak dengan hook B revisi, (2) apakah label sumber muat dalam satu baris di zona aman, (3) apakah sampel sudah memenuhi catatan visual 2–4. Keputusan akhir ada di pemilik.
