# Brief Render untuk Claude — Episode Solstis Desember, Versi Claude

Tanggal: 22 Desember 2026. Dari: Muse, atas permintaan pemilik.
Pemilik ingin melihat render versi Claude dari episode ini, seperti uji render episode black hole. Narasi Brave final terlampir di folder ini (`solstis-narasi-brave.mp3` / `.wav`, 31,28 detik) — pakai suara dan timing yang sama dengan render Muse v1 supaya bisa dibandingkan adil.

## Bahan di folder ini
- `BRIEF-UNTUK-CLAUDE.md` — brief awal + pilihan hook.
- `VALIDASI-CLAUDE.md` — validasi Claude (PR #5): hook B revisi, narasi 5 adegan, label, catatan visual. Ini acuan utama.
- `NASKAH.md` — narasi final persis rekaman + timing adegan terukur.
- `STORYBOARD.md` — acuan visual per adegan.
- `SUMBER.md` — sumber angka dan klaim terlarang.
- `solstis-narasi-brave.mp3` / `.wav` — narasi Brave final.

## Format yang diminta
- Preset Simulasi Bersih: satu shot kontinu, partikel, latar hitam, palet terbatas, label kecil garis penunjuk sinkron kata.
- 1080×1920, 60fps, H.264 bitrate ±8 Mbps, AAC 192 kbps, faststart.
- Subtitle single line frasa pendek (maks ±5 kata) di zona atas ±20% frame, karaoke kata emas — aman dari UI Facebook/TikTok (bawah ±35% dan rel kanan tertutup UI).
- Label sumber: `SIMULASI TIDAK BERSKALA • WAKTU SOLSTIS: BMKG • LAMA SIANG: HITUNGAN ASTRONOMIS`.
- Musik + SFX: bebas memilih; versi Muse memakai ambient space sintesis kode sendiri, musik ~3,5 LU di bawah narasi, loudness final ~-15,5 LUFS. Tanpa stok berisiko lisensi, tanpa kredit AI berbayar.
- QC terukur: ffprobe, loudness, frame tiap adegan dari MP4 final, label tidak terpotong.
- Publikasi HOLD sampai pemilik menonton/mendengar. AI label ON (narasi sintetis).
- Kata "hari ini" di narasi hanya benar untuk 22 Desember 2026.

## Hasil yang diharapkan
File video hasil render Claude di-commit ke folder ini (atau PR) beserta catatan QC terukur, supaya pemilik bisa membandingkan versi Muse v1 (31,77 detik, 31,6 MB, -15,5 LUFS) dengan versi Claude.
