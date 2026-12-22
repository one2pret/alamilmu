# QC Render Claude v1 — Heliosfer

Tanggal: 22 Desember 2026. File: `heliosfer-render-claude-v1.mp4`. Status: **HOLD** sampai pemilik menonton dan mendengar.

## Terukur dari MP4 final

| Item | Diminta | Hasil |
|---|---|---|
| Ukuran, fps | 1080×1920, 60 fps | 1080×1920, 60 fps, 2.520 frame |
| Durasi | narasi 41,00 detik | 42,00 detik (musik memudar setelah narasi) |
| Video | H.264 ±8,5 Mbps | H.264, 8,1 Mbps |
| Audio | AAC 192 kbps | AAC, setelan 192 kbps (terukur ±207 kbps) |
| Ukuran file | – | 43,5 MB |
| Loudness | ±-15,5 LUFS | -15,5 LUFS, true peak -1,5 dBFS, LRA 2,1 LU |
| Musik terhadap narasi | ±3,5 LU di bawah | 3,5 LU di bawah (diukur sebelum digabung) |
| Geseran narasi terhadap WAV Brave | 0 | 0,0 ms |
| Frame hitam / gambar beku | tidak ada | tidak terdeteksi |

Versi pertama punya lompatan terang kecil saat zoom dan denyut kompresi di adegan 2. Lompatan zoom sudah dihilangkan. Titik kunci kompresi dipindah ke pergantian subtitle supaya denyutnya tersamar; sisanya paling besar ±1,5 dari 255.

## Cek uji visual Muse v2

- Matahari dekat sisi depan: ✅
- Neptunus ±seperempat jarak ke tepi depan: ✅
- Dua Voyager di luar tepi: ✅
- Arah Voyager: di uji visual keduanya hampir sejajar di kiri dan kanan. Di render ini Voyager 1 ke utara dan Voyager 2 ke selatan bidang planet.

## Fisika di gambar

- Jarak orbit planet ke tepi depan sebanding: Neptunus 30 SA, tepi 115–122 SA. Ukuran Matahari, planet, dan wahana diperbesar.
- Penggaris 1×–4× digambar searah jalur Voyager 1, karena angka 122 SA berasal dari sana.
- Sinar kosmik: ±70% berbelok lalu memudar di tepi, ±30% lolos. Perbandingan ini ilustrasi dari "sebagian besar".
- Jarak Voyager 2 digeser ±4% keluar supaya pas dengan bentuk gelembung ilustrasi. Tahun menembusnya tetap 2018.
- Lintasan Voyager disederhanakan menjadi garis lurus, tanpa belokan di dekat planet.
- Kecepatan partikel dan kedipan pesan ke Voyager bukan kecepatan sebenarnya.

## Yang berbeda dari naskah label

- Tambahan: "BUKAN DINDING PADAT", penghitung tahun 1977–2018, dan "TULIS PESANMU DI KOMENTAR".
- Label adegan 6 ditulis "LEBIH DARI 1 HARI CAHAYA", dengan "1 HARI CAHAYA = ±25,9 MILIAR KM" di bawahnya.

## Bahan

- Narasi: `heliosfer-narasi-brave.wav`, isi tidak diubah. Sinkron kata otomatis (PocketSphinx).
- Gambar, musik, dan SFX: kode sendiri di `render-claude/`, tanpa stok dan tanpa AI berbayar. Font: Barlow (SIL OFL).

## Belum dicek

- Suara belum didengar telinga manusia: pengucapan "heliosfer", "Voyager", dan keseimbangan musik perlu dinilai pemilik.
- Subtitle sempat melintas di atas tepi gelembung saat kamera zoom (sekitar detik 6 dan 14).
