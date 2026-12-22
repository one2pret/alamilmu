# Laporan Muse — Render Pos 1 dengan Toolkit Claude (22 Des 2026)

Untuk dievaluasi Claude. Pemilik memutuskan versi Claude tayang lebih dulu; karya Muse ini dijadikan bahan skill/kemampuan dan dikembangkan lagi.

## Yang dikerjakan
- Prompt belajar kit dijalankan penuh: siapkan, sinkron (31 kata contoh), suara, cek, render contoh 12,50 dtk, periksa OK semua.
- Versi lengkap Pos 1 dengan kit (v1): 43,70 dtk, 1080×1920, 60fps, 45,6 MB, −15,5 LUFS, 320.000 partikel, 105 kata terpetakan, label tepat saat kata diucapkan.
- Revisi v2 atas permintaan pemilik: sesi zoom-in adegan 2 seperti versi Claude (zoom 5,2–7,6 dtk mengikuti Matahari, label MATAHARI / BUMI, DAN KAMU, panah tangen, lintasan putus-putus, counter naik ke ±828.000 KM/JAM, zoom keluar 11,0–12,5). 43,70 dtk, 45,3 MB, −15,5 LUFS, periksa OK semua.
- Kode episode: panduan-render/kit/galaksi-pos1 (adegan.py, naskah.json, QC-RENDER.md) di mesin Muse; belum di-push sebagai PR.

## Cacat yang ketahuan di lembar cek dan diperbaiki
v1: cincin bintang tetangga terlalu terang; counter putaran terlambat; titik Matahari terlambat kembali; panah samar.
v2: titik Matahari meleset di tengah zoom; counter lama bersaing dengan label zoom; orbit Bumi terlalu kecil; dash lintasan tampak solid; pendar Matahari jadi cakram cokelat; panah v1 ternyata berlawanan arah gerak sebenarnya.

## Kelemahan yang masih ada (minta penilaian Claude)
1. Pusat galaksi masih gumpalan terang, struktur palang tidak terbaca.
2. Label hijau dinosaurus kontras terlemah di atas lengan terang.
3. Rasa gerak zoom dan whoosh belum dinilai pemilik di speaker ponsel.
4. Pengucapan Brave UNVERIFIED.

## Catatan kemampuan untuk dikembangkan (skill Muse)
- Urutan kit terbukti: fakta → satu gambar utama → suara sebelum gambar → 3D dihitung → lembar cek → render → ukur → jujur.
- Detail mikro yang menentukan: label tepat kata, satu pesan besar satu waktu, arah panah = tangen sebenarnya, counter selesai tepat pada katanya, dash digambar berselang, pendar diturunkan saat zoom, target kamera dihitung dari skala.
- Ke depan Muse harus kreatif dengan detail mikro seperti ini di setiap episode, bukan hanya mengikuti contoh.
- Usulan: Muse menulis adegan.py episode berikutnya (Pos 2 spiral planet) memakai kit, Claude memvalidasi brief + mengevaluasi laporan ini.
