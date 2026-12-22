# QC Render Claude v1 — Solstis Desember

Tanggal: 22 Desember 2026. File: `solstis-render-claude-v1.mp4`. Status: **HOLD** sampai pemilik menonton dan mendengar.

## Terukur dari MP4 final

| Item | Diminta | Hasil |
|---|---|---|
| Ukuran, fps | 1080×1920, 60 fps | 1080×1920, 60 fps, 1.920 frame |
| Durasi | narasi 31,28 detik | 32,00 detik (musik memudar setelah narasi) |
| Video | H.264 ±8 Mbps | H.264, 8,5 Mbps |
| Audio | AAC 192 kbps | AAC, setelan 192 kbps (terukur ±206 kbps) |
| Faststart | ya | dibuat dengan `+faststart` |
| Ukuran file | – | 35,0 MB |
| Loudness | ±-15,5 LUFS | -15,5 LUFS, true peak -1,3 dBFS, LRA 1,9 LU |
| Musik terhadap narasi | ±3,5 LU di bawah | 3,5 LU di bawah (diukur sebelum digabung) |
| Geseran narasi terhadap WAV Brave | 0 | 0,0 ms (korelasi silang) |
| Frame hitam / gambar beku | tidak ada | tidak terdeteksi |

Frame diperiksa dari MP4 final di semua adegan (5,7 · 12,8 · 15,8 · 18,9 · 23 · 25 · 28,2 · 31,9 detik): label tidak terpotong, teks penting berada di atas 65% tinggi frame.

## Fisika di gambar

- Bumi dihitung 3D, bukan digambar tangan: sumbu miring 23,44°, arah cahaya sesuai solstis Desember, terminator dari hitungan cahaya.
- Kutub utara gelap, kutub selatan terang. Matahari tegak lurus di 23,4° LS, melintasi Australia.
- Indonesia selalu di sisi siang. Biru/emas di adegan 5 menandai tim, bukan malam/siang.
- Batang perbandingan mulai dari nol; panjangnya sebanding dengan 11j47m dan 12j45m.
- Garis dari khatulistiwa (23 Sep) ke 23,4° LS (22 Des) adalah jejak titik Matahari tegak lurus sejak ekuinoks.

## Yang berbeda dari storyboard

- Label sumber dibuat dua baris supaya terbaca di ponsel.
- Tambahan di akhir: "TULIS KOTAMU DI KOMENTAR" dan nama delapan kota.
- Tambahan di adegan 3: "KUTUB UTARA: GELAP 24 JAM" dan "KUTUB SELATAN: TERANG 24 JAM".

## Bahan

- Narasi: `solstis-narasi-brave.wav`, tidak diubah isinya. Sinkron kata dari penyelarasan otomatis (PocketSphinx).
- Musik dan SFX: sintesis kode sendiri (`render-claude/aud.py`), tanpa stok dan tanpa AI berbayar.
- Peta: Natural Earth lewat paket `world-atlas` (domain publik). Font: Barlow (SIL OFL).
- Kode: folder `render-claude/`.

## Belum dicek

- Suara belum didengar telinga manusia: pengucapan Brave dan keseimbangan musik perlu dinilai pemilik.
- Render Muse v1 tidak ada di repo, jadi belum saya bandingkan.
- Narasi "hari ini" dan "dini hari tadi" hanya benar bila terbit 22 Desember 2026.
