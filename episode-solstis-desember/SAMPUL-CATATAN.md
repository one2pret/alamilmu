# Catatan Sampul Solstis — Muse, 23 Des 2026

## Lima pilihan teks (prompt 7)
1. **"Jakarta terpanjang, Medan terpendek, kotamu tim mana?"** — 7 kata. Terpilih awal: paling dekat hook tervalidasi, kontras + pertanyaan komentar, tanpa "hari ini" sehingga tidak kedaluwarsa sesudah 22 Des.
2. "Siang terpanjang, tapi bukan untuk semua" — 6 kata. Ditolak: tanpa kota, gambar harus bekerja lebih keras.
3. "Sabang Rote beda 58 menit" — 5 kata. Ditolak: angka konkret tetapi kurang emosional, tidak mengundang jawaban.
4. "Sumbu Bumi miring, siangmu berubah" — 5 kata. Ditolak: lebih teknis, kejutannya lemah.
5. "Selatan tim panjang, utara tim pendek" — 6 kata. Ditolak: kontrasnya kalah kuat dari Jakarta–Medan.

## Dua kelemahan versi pertama (ditemukan sendiri)
1. Bola Bumi memenuhi seluruh frame, teks menumpang di atas biru terang dan Australia mendominasi. Diperbaiki: skala 0,95 ke 0,82 dan geser diatur.
2. Indonesia terlalu putih menyilaukan dan kota Jakarta/Medan tidak tertandai. Momen diganti ke detik 2,0; penandaan kota belum selesai di versi pertama.

## Perbaikan sesudah ULASAN-SAMPUL.md Claude (tanpa menyalin sampul-claude.png)
1. Kata "siang" ditambah: atas "SIANG JAKARTA / TERPANJANG,".
2. Jakarta dan Medan ditandai tanda() berlabel lewat sampul_gambar() — gambar kini membuktikan kata.
3. Skala diperbesar 0,82 ke 1,25, geser [110, 80] ke Indonesia; Australia keluar dari fokus, terang 1,4.
4. Satu kata kuning besar per baris: "TERPANJANG," menonjol; bawah "MEDAN TERPENDEK / KOTAMU TIM MANA?" (8 kata total).
Hasil sampul.py: OK. Di sampul-cek.jpg kata kuning terbaca di lebar 90 px, kalimat utuh di potongan 3:4, label kota tidak menabrak teks.
Kelemahan tersisa menurut saya: label MEDAN masih dekat tepi kiri (tetapi utuh), dan daratan Indonesia sangat putih sehingga tanda kota bergantung pada tepi hitamnya.
