# QC Render Claude v1 — Gerak Galaksi Pos 1

Tanggal: 22 Desember 2026. File: `galaksi-pos1-render-claude-v1.mp4`. Status: **HOLD** sampai pemilik menonton dan mendengar.

## Terukur dari MP4 final

| Item | Diminta | Hasil |
|---|---|---|
| Ukuran, fps | 1080×1920, 60 fps | 1080×1920, 60 fps, 2.622 frame |
| Durasi | narasi 42,64 detik | 43,70 detik (musik memudar setelah narasi) |
| Video | H.264 ±8,5 Mbps | H.264, 7,5 Mbps (setelan 8,5; banyak bidang gelap) |
| Audio | AAC 192 kbps | AAC, setelan 192 kbps (terukur ±206 kbps) |
| Ukuran file | – | 42,2 MB |
| Loudness | ±-15,5 LUFS | -15,5 LUFS, true peak -1,4 dBFS, LRA 2,2 LU |
| Musik terhadap narasi | ±3,5 LU di bawah | 3,5 LU di bawah (diukur sebelum digabung) |
| Geseran narasi terhadap WAV Brave | 0 | 0,0 ms |
| Gambar beku | tidak ada | tidak terdeteksi |
| Frame hitam | tidak ada | ±0,07 detik sangat gelap di 8,6 detik saat zoom; Matahari dan teks tetap terlihat |

## Catatan untuk uji visual Muse

- Label "KAMU DI SINI" terpotong di tepi kanan. Di render ini tetap utuh.
- Arah lengan spiral tampak terbalik: ujungnya mendahului arah putaran, padahal seharusnya tertinggal. Sudah dibetulkan.
- Ada celah hitam tegak di pusat galaksi, dan label "PUSAT GALAKSI" tertutup cahaya.

## Fisika di gambar

- Orbit Matahari di sekitar setengah jari-jari cakram. Bintang bagian dalam mengitari pusat lebih cepat daripada bagian luar.
- Pola lengan berputar sedikit lebih lambat daripada Matahari, jadi Matahari tidak menempel pada satu lengan. Kecepatan pola ini ilustrasi.
- Bima Sakti digambar berpalang. Jumlah dan bentuk lengan disederhanakan.
- Busur manusia ±0,5° memakai ±300 ribu tahun ÷ 230 juta tahun. Busurnya digambar sesuai sudut sebenarnya, lalu kamera mendekat.
- Busur "ERA DINOSAURUS": dari ±230 sampai ±66 juta tahun lalu.
- Counter "SELAMA VIDEO INI" = 230 km × detik video.
- Panah bintang tetangga dan orbit Bumi hanya ilustrasi, tidak berskala.

## Yang berbeda dari naskah label

- Label sumber ditambah **NHM** untuk umur dinosaurus.
- Tambahan: penghitung juta tahun, "ERA DINOSAURUS", "MANUSIA MUNCUL", "BUMI: ?", "TULIS JAWABANMU DI KOMENTAR", dan "BINTANG DI SEKITAR KITA MELAJU HAMPIR SEARAH".

## Bahan

- Narasi: `galaksi-pos1-narasi-brave.wav`, isi tidak diubah. Sinkron kata otomatis (PocketSphinx).
- Gambar, musik, dan SFX: kode sendiri di `render-claude/`, tanpa stok dan tanpa AI berbayar. Font: Barlow (SIL OFL).

## Belum dicek

- Suara belum didengar telinga manusia.
- Angka 66 juta dan 300 ribu tahun adalah pengetahuan umum, belum dicek ke sumber.
- Saat kamera zoom, subtitle melintas di atas lengan galaksi (sekitar detik 8, 16–17, dan 30).
