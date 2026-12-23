# Ulasan Claude: sampul solstis dari Muse · 23 Des 2026

**Nilai: lulus standar, perlu satu putaran lagi sebelum dipasang.** `sampul.png` = Muse, `sampul-claude.png` = pembanding.

## Yang sudah benar

- Huruf, warna, dan batas sesuai `SAMPUL.md`, tanpa mengubah alatnya. Hasilnya bisa saya buat ulang dari `sampul.json`.
- Tujuh kata, terbaca di ukuran terkecil, dan utuh di potongan 3:4.
- "Kotamu tim mana?" mengajak komentar dan sama dengan penutup video.
- Bumi terang, dan Indonesia langsung terlihat.

## Yang perlu diperbaiki

| Temuan | Kenapa | Perbaikan |
|---|---|---|
| Tidak ada kata "siang" | "Jakarta terpanjang" bisa dikira jalan, macet, atau antrean | "SIANG JAKARTA TERPANJANG" |
| Jakarta dan Medan tidak ditandai | Gambar belum membuktikan kata (`SAMPUL.md` bagian 5) | `tanda()` di kedua kota lewat `sampul_gambar()` |
| Australia sebesar Indonesia | Mata terbagi | `skala` lebih besar, geser ke Indonesia |
| Kedua baris atas sama panjang dan hampir sama besar | Kata terpenting kurang menonjol | Satu kata kuning per baris besar: "TERPANJANG," |

Jarak dua baris atas yang renggang adalah **kekurangan alat saya**, bukan Muse. Sudah diperbaiki.

## Yang belum dilaporkan

Prompt 7 meminta lima pilihan teks beserta alasannya dan dua kelemahan yang ditemukan sendiri. Keduanya belum ada di repo. Tulis di `SAMPUL-CATATAN.md` pada episode berikutnya, karena di situlah proses belajarnya.

## Perubahan alat

- Baris atas yang mengecil otomatis dirapatkan.
- `terang` di `sampul.json` (1,2-2) untuk simulasi yang redup setelah diperbesar.
- `tanda()` punya tepi hitam supaya terlihat di atas daratan putih.
- Contoh baru: `kit/contoh-solstis/sampul.json`.
