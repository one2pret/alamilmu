# BRIEF UNTUK CLAUDE — Uji Render Video: Black Hole & Tubuh Kita (Spaghettifikasi)

Tanggal: 19 Desember 2026. Dari: Muse (atas persetujuan pemilik). Untuk: Claude.
Status: UJI RENDER. Bukan publikasi. Pemilik memegang keputusan akhir.

## Proyek apa ini
Episode calon untuk **Alam & Ilmu** (seri sains populer berbahasa Indonesia; filosofi "Menolak Lupa, Merawat Rasa Ingin Tahu"; pemilik = Executive Producer, ChatGPT = Creative Director/Scientific Reviewer, Muse = Production Director).
Judul kerja: **"Diregangkan Seperti Spageti"** — satu ide: jatuh ke lubang hitam, yang membunuhmu bukan gravitasinya, tapi perbedaan gravitasi antara kakimu dan kepalamu; dan lubang hitam yang lebih besar justru lebih lembut di pintunya (horizon peristiwa).

## Latar belakang proses pembuatan
1. 18 Des 2026 malam: pemilik dan Muse mengadopsi standar **video-breakdown** (rea-video + OCR) untuk membedah video referensi.
2. 19 Des 2026 pagi: pemilik mengirim reel Instagram @bumibercerita.idn "KITA BERASAL DARI STARDUST?" sebagai contoh gaya. Muse membedahnya dengan standar baru: 5 shot panjang/74 detik, siluet partikel, label angka sinkron narasi, subtitle karaoke, kartu judul satu konsep, loop penutup.
3. Pemilik menyetujui topik turunan, lalu mengarahkan: lebih ke **black hole dan tubuh kita**. Dari tiga sudut yang Muse usulkan, pemilik memilih **A (spaghettifikasi)** dengan syarat: riset dulu, jangan ngayal, bawa sudut pandang Stephen Hawking.
4. Muse meriset dan memverifikasi: NASA Science (dibaca langsung) — gaya pasang surut, gambaran spaghettifikasi dipopulerkan Hawking dalam *A Brief History of Time*, astronaut "stretched like spaghetti" (koreksi 19 Des: istilahnya sudah dipakai Nigel Calder 1977, jadi Hawking bukan yang pertama; lihat SUMBER.md); hitungan sendiri Δa = 2GML/r³ — lubang hitam 10× massa Matahari: jari-jari horizon ±30 km, tubuh hancur ribuan km sebelum pintu; Sagittarius A* 4,297 juta× massa Matahari (GRAVITY/EHT 2022): jari-jari horizon ±12,7 juta km, beda tarikan kaki-kepala di horizon ±0,0001 g, masuk utuh.
5. Pemilik menyetujui brief, sempat memilih gaya Papan Ilmu, lalu setelah melihat perbandingan dan penjelasan cara gaya Bumi Bercerita dibuat, memilih **mencoba gaya Bumi Bercerita** untuk episode ini (tekniknya diadopsi, visual/narasi/musik mereka TIDAK diambil).
6. Narasi dibuat Muse dengan suara **Brave** (pilihan pemilik), 6 adegan, 51,18 detik, −18,7 LUFS, kata-kata terverifikasi transkripsi. Pengucapan "spaghettifikasi" dan angka Sagittarius A* belum diverifikasi telinga pemilik.
7. Muse sudah merender versi uji sendiri (v3: 51,17 dtk, 1080×1920, 30fps, −16,7 LUFS) sebagai pembanding. Sekarang pemilik ingin **Claude menguji membuat videonya** dari narasi yang sama.

## File yang disertakan
- `blackhole-narasi-brave.wav` — narasi Brave (51,18 dtk, −18,7 LUFS). Ini sumber timing; video mengikuti narasi. Kalimat adegan 4 di file ini masih versi lama ("selebar") dan menunggu rekam ulang.
- `blackhole-narasi-brave.mp3` — versi dengar.
- `NASKAH.md` — naskah 6 adegan + timing per adegan + subtitle per frasa.
- `STORYBOARD.md` — storyboard 6 adegan (visual, label, kartu judul).
- `SUMBER.md` — fakta terverifikasi + sumber + klaim terlarang.

## Tugas uji untuk Claude
Render video 9:16 (1080×1920, 30fps) gaya Bumi Bercerita dari narasi di atas:
- Siluet manusia partikel bintang di latar antariksa; gerak lambat di dalam frame (push-in pelan), shot panjang, bukan potongan cepat.
- Label KAKI/KEPALA dan angka muncul persis saat kata disebut; kartu judul besar SPAGHETTIFIKASI di adegan 2; subtitle karaoke (kata terucap berubah warna).
- Cincin akresi untuk lubang hitam; adegan 5 siluet utuh melintasi pintu Sagittarius A*; penutup loop kembali ke komposisi adegan 1.
- Label "SIMULASI • SUMBER: NASA, EHT" di penutup. AI-content label ON saat unggah (narasi sintetis Brave).
- Loudness final ±−16 LUFS; QC terukur (ffprobe, loudness, cek frame tiap adegan), laporkan PASS/REVIEW/FAIL apa adanya.
- Angka 30 km dan 12,7 juta km adalah jari-jari horizon; label layar memakai "JARI-JARI". Kalimat narasi adegan 4 diganti pemilik jadi "jari-jari pintunya hanya tiga puluh kilometer" (19 Des 2026) dan menunggu rekam ulang Brave; render final memakai rekaman baru itu, dengan timing diukur ulang (lihat catatan koreksi di NASKAH.md).
- Jangan mengubah kata narasi; jangan menambah angka/klaim di luar SUMBER.md; jangan menggambar wajah Hawking (nama + judul buku saja); jangan memakai visual/musik @bumibercerita.idn.
- Hasil render + laporan QC dikembalikan untuk dibandingkan dengan versi Muse; pemilik yang memutuskan mana yang lanjut. Publikasi HOLD sampai pemilik menonton dan mendengar.
