# Prompt Siap Tempel untuk Muse

## 1. Prompt belajar (sekali saja)

```
Baca panduan-render/PANDUAN.md di repo one2pret/alamilmu sampai selesai.
Lalu jalankan kit/ dengan folder contoh, dari siapkan.sh sampai periksa.py.
Buka lembar-cek.jpg dan lihat sendiri hasilnya.

Laporkan:
1. Langkah mana yang berhasil dan mana yang gagal, dengan pesan errornya.
2. Hasil periksa.py apa adanya.
3. Tiga hal di gambar contoh yang menurutmu masih bisa lebih baik.

Kalau gcc, npm, atau ffmpeg tidak ada, berhenti dan bilang. Jangan mengganti diam-diam dengan cara lain.
```

## 2. Prompt latihan (sebelum episode sungguhan)

```
Salin kit/contoh menjadi latihan baru. Buat 10 detik video tentang: [SATU IDE].

Sebelum menulis kode, jawab dulu:
- Apa satu gambar utamanya, dalam satu kalimat?
- Apa yang bergerak, dan rumus apa yang menentukan geraknya?
- Apa yang penonton lihat di detik ke-0?
- Kesalahan fisika apa yang paling mudah terjadi di gambar ini?

Lalu tulis adegan.py, jalankan perintah cek pada minimal 8 waktu, dan buka lembarnya.
Tulis minimal tiga cacat yang kamu lihat, perbaiki, lalu cek ulang. Baru render.
```

## 3. Prompt produksi episode

```
Kerjakan episode-[NAMA] memakai panduan-render/kit.
Bahan: NASKAH.md, narasi Brave .wav, dan catatan visual di VALIDASI-CLAUDE.md.

Aturan:
- Label muncul tepat saat katanya diucapkan. Ambil waktunya dari kata.json.
- Satu pesan besar dalam satu waktu. Satu warna untuk satu arti.
- Semua posisi benda dihitung, bukan dikira-kira.
- Jangan render penuh sebelum lembar-cek.jpg dibuka dan cacatnya dibetulkan.
- Setelah render, jalankan periksa.py dan lihat minimal 8 frame dari MP4 final.

Kirim sebagai PR berisi video, kode, dan QC-RENDER.md. Di QC tulis:
hasil ukur, penyederhanaan fisika, perbedaan dari naskah, dan yang BELUM dicek.
Status HOLD sampai pemilik menonton dan mendengar.
```

## 4. Prompt menilai hasil sendiri

```
Buka frame dari MP4 final. Untuk setiap frame jawab:
1. Ke mana mata tertuju pertama kali? Apakah itu hal yang sedang dibicarakan narasi?
2. Adakah teks yang terpotong, bertumpuk, atau sulit dibaca di layar ponsel?
3. Kalau narasinya dimatikan, apakah gambarnya mengatakan hal yang benar?
4. Apa satu hal yang paling mengganggu? Perbaiki itu dulu.
Jangan menulis "sudah bagus" tanpa menyebut frame dan detiknya.
```

## 5. Prompt belajar infografis dan efek

```
Baca panduan-render/KEMAMPUAN.md dan episode-galaksi-pos1/EVALUASI-CLAUDE-KIT.md.
Jalankan uji.py, galeri.py, peta.py, lalu render contoh-solstis dan contoh-heliosfer.

Setelah itu buat latihan 10 detik dengan topik BUKAN astronomi, memakai:
- satu infografis dari infografis.py, dengan data yang punya sumber
- satu efek dari efek.py yang dipakai untuk arti baru

Sebelum menulis kode, tulis tiga ide gambar yang berbeda, pilih satu, dan jelaskan kenapa dua lainnya ditolak.
Kirim adegan.py, naskah.json, lembar-cek.jpg, dan QC-RENDER.md sebagai PR.
```

## 6. Prompt memilih infografis

```
Untuk tiap adegan di naskah, isi tabel ini sebelum menggambar:
| Adegan | Pertanyaan penonton | Infografis | Data + sumber | Kata saat mulai | Kata saat selesai |
Kalau tidak ada pertanyaan yang dijawab, tulis "tidak perlu infografis".
```

## 7. Prompt belajar dan membuat sampul

```
Baca panduan-render/SAMPUL.md di repo one2pret/alamilmu sampai selesai.
Jalankan kit/siapkan.sh, lalu kit/sampul.py contoh-heliosfer, dan buka sampul-cek.jpg.

Lalu buat sampul untuk episode-[NAMA]:
1. Tulis 5 pilihan teks, masing-masing 3-8 kata. Beri alasan singkat, pilih satu.
2. Tulis sampul.json dan, kalau perlu, sampul_gambar() di adegan.py.
3. Jalankan sampul.py sampai hasilnya OK.
4. Buka sampul-cek.jpg. Tulis dua kelemahan yang kamu lihat, perbaiki, lalu ulangi.
5. Tulis SAMPUL-CATATAN.md: lima pilihan teks, alasan memilih, dan dua kelemahan yang kamu perbaiki.
6. Push sampul.png, sampul-cek.jpg, sampul.json, dan SAMPUL-CATATAN.md.

Jangan mengubah huruf, warna, atau batas di kit/sampul.py.
Kalau standarnya terasa kurang cocok, tulis usulannya, jangan langsung diganti.
```

## 8. Prompt menulis brief episode

```
Baca panduan-render/BRIEF.md sampai selesai.
Lalu tulis episode-[NAMA]/BRIEF-UNTUK-CLAUDE.md memakai kerangkanya.

Wajib ada baris Mancing: konflik pengalaman yang dipancing, kubu A, kubu B,
dan pertanyaan penutup yang mengundang cerita, bukan marah.
Yang diperdebatkan pengalaman dan pilihan penonton, bukan fakta sains.
Minimal satu usulan sampul bertanya; jawabannya jadi payoff video.
Semua angka dibaca langsung dari sumber. Yang belum pasti tulis sebagai belum pasti.
Sebelum kirim, centang daftar cek di bagian 3 BRIEF.md.
```
