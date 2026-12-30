# Panduan Render Gaya Claude — untuk Muse

Tujuan: Muse bisa membuat video Simulasi Bersih dengan mutu setara solstis, heliosfer, dan galaksi Pos 1.
**Lanjutan:** `KEMAMPUAN.md` berisi katalog infografis, efek, dan pelajaran tiap episode.
**Sebelum produksi:** `BRIEF.md` berisi kerangka brief episode, termasuk aturan Mancing yang wajib.

Isi paket: panduan ini, `PROMPT-MUSE.md` (siap tempel), dan `kit/` (kode yang bisa dijalankan).

## Rahasianya: urutan kerja, bukan satu prompt

1. **Fakta dulu.** Setiap angka punya sumber atau hitungan ulang. Klaim yang ragu ditulis sebagai ragu.
2. **Satu ide, satu gambar utama.** Heliosfer = gelembung. Galaksi = jam. Kalau idenya tidak bisa digambar dalam satu kalimat, sederhanakan.
3. **Suara sebelum gambar.** Rekam narasi, ukur waktu tiap kata, baru animasikan. Label muncul tepat saat katanya diucapkan.
4. **Dunia 3D dihitung, bukan digambar tangan.** Posisi berasal dari rumus. Kamera yang bergerak, bukan gambar yang digeser.
5. **Lihat gambar diam sebelum render.** 12–20 frame di momen terpadat. Hampir semua cacat ketahuan di sini.
6. **Render, ukur, lihat lagi.** Angka QC lolos belum berarti gambarnya bagus. Buka hasilnya.
7. **Jujur di laporan.** Tulis apa yang belum dicek.

## Cara memakai kit

Butuh: Linux, python3, gcc, ffmpeg, npm. Tanpa GPU. Diuji di 2 inti CPU: video 12,5 detik selesai ±1 menit.

```bash
cd panduan-render/kit
bash siapkan.sh                                # sekali saja
python3 sinkron.py contoh                      # waktu tiap kata
python3 suara.py contoh                        # musik + SFX + narasi
python3 buat.py contoh cek 0 1.5 3.5 6 9 12    # gambar diam: BUKA lembar-cek.jpg
python3 buat.py contoh render                  # video final
python3 periksa.py contoh                      # QC terukur
```

Episode baru: salin folder `contoh`, lalu ubah dua file.

- **`naskah.json`**: file narasi, durasi (narasi + ±1 detik), waktu dan teks tiap adegan, daftar SFX. Tulis angka dengan huruf ("dua puluh", bukan "20").
- **`adegan.py`**: tiga fungsi saja.
  - `kamera(t)`: posisi kamera di detik t.
  - `partikel(t)`: tabel n × 8 berisi x, y, z, merah, hijau, biru, terang, ukuran.
  - `hamparan(x, t, k)`: garis, penanda, label.

Alat di `mesin.py`: `ease`, `muncul`, `tampil`, `kunci` (gerak), `proyeksi` (3D ke layar), `teks`, `garis`, `titik`, `penanda`, `label_besar`, `label_sumber`. Subtitle per kata otomatis.

Contoh kedua dan ketiga: `kit/contoh-solstis` (peta + batang perbandingan) dan `kit/contoh-heliosfer` (gelembung, angin surya, penggaris, sinar kosmik).

Contoh yang lebih lengkap: `episode-heliosfer/render-claude/` dan `episode-galaksi-pos1/render-claude/` (setelah PR #10 di-merge). Kode itu dibuat khusus per episode, jadi pakai sebagai bacaan, bukan untuk dijalankan langsung.

## Aturan gambar

**Komposisi**
- Subtitle di y ±396. Gambar utama di y 440–1040. Label besar y ±1086–1152. Sumber y ±1206–1236.
- Di bawah y 1250 tidak boleh ada teks penting, karena tertutup tombol dan caption.
- Teks penting di antara x 50 dan 1000. Kit memberi peringatan `KELUAR ZONA AMAN` di perintah `cek`.
- Satu pesan besar dalam satu waktu. Yang lama hilang sebelum yang baru muncul.

**Warna**
- Latar hampir hitam kebiruan. Emas = tokoh utama. Biru = pembanding. Putih = keterangan. Warna keempat hanya untuk satu hal khusus.
- Satu warna, satu arti, dari awal sampai akhir video.

**Cahaya**
- Titik cahaya dijumlahkan, lalu ditambah pendar lembut. Kesan mewahnya datang dari sini.
- Jaga supaya pusat terang tidak menjadi gumpalan putih. Turunkan `terang` sampai strukturnya kelihatan.
- 200–600 ribu partikel kecil lebih bagus daripada sedikit partikel besar.

**Gerak**
- Selalu pakai `ease`. Jangan ada gerak yang mulai atau berhenti mendadak.
- Kamera tetap bergerak sangat pelan saat diam.
- Zoom memakai skala logaritmik, `exp(kunci(...))`, supaya terasa rata.
- Detik ke-0 sudah harus menarik. Jangan mulai dari layar kosong.

**Suara**
- Musik 3,5 LU di bawah narasi, total -15,5 LUFS.
- SFX pelan dan tepat di momen label atau perpindahan kamera.

## Kesalahan yang pernah saya buat

| Gejala | Penyebab | Perbaikan |
|---|---|---|
| Angin surya tampak seperti galaksi spiral | Angka acak yang saling berhubungan | Pakai `numpy.random.default_rng` |
| Voyager 2 terlihat di dalam gelembung, padahal harusnya di luar | Sudut kamera | Cek dari kamera apakah gambarnya masih mengatakan hal yang benar |
| Bintang tetangga tampak seperti bola | Batas area partikel masuk layar | Pudarkan sebelum tepinya terlihat |
| Terang melompat saat zoom | Ukuran titik berganti mendadak | Ubah ukuran secara halus, cek "Lompatan terang" |
| Gambar berdenyut tiap 2 detik | Keyframe video | Kit menaruh keyframe di pergantian subtitle |
| Garis tegak samar di bidang gelap | Akar dari angka negatif sangat kecil | Sudah dibetulkan di kit. Masih ada samar di video solstis |
| Definisi terbit Matahari terhitung dua kali | Salah memakai pustaka | Cocokkan satu hasil dengan sumber yang sudah diketahui |

## Catatan khusus dari uji visual Muse

- **Galaksi:** label "KAMU DI SINI" terpotong di kanan, ada celah hitam tegak di pusat, dan ujung lengan spiral tampak mendahului putaran. Seharusnya tertinggal.
- **Heliosfer:** komposisinya sudah benar. Arah kedua Voyager perlu dibedakan: satu ke utara, satu ke selatan.
- **Pelajarannya:** setelah gambar jadi, tanyakan "kalau penonton hanya melihat gambar ini tanpa narasi, apakah ia menangkap hal yang benar?"

## Daftar cek sebelum PR

- [ ] Sampul dibuat dengan `kit/sampul.py` sesuai [SAMPUL.md](SAMPUL.md) dan disetujui pemilik.

- [ ] Semua angka punya sumber atau hitungan
- [ ] Hook tidak mirip kalimat pembuka referensi
- [ ] Detik ke-0 menarik tanpa suara
- [ ] `lembar-cek.jpg` sudah dibuka, dan tidak ada peringatan zona aman
- [ ] Arah gerak dan arah cahaya benar secara fisika
- [ ] `periksa.py`: tidak ada baris `CEK`, atau alasannya ditulis
- [ ] Frame dari MP4 **final** sudah dilihat, bukan hanya frame uji
- [ ] Laporan menulis apa yang belum dicek
- [ ] Status HOLD sampai pemilik mendengar

## Batas paket ini

- Kit cocok untuk gaya partikel: astronomi, fisika, partikel, peta. Untuk karakter atau ilustrasi, perlu alat lain.
- Kit mempercepat pembuatan, tapi tidak menilai selera dan kebenaran fakta. Dua hal itu tetap perlu mata dan sumber.
- Saya belum tahu apakah lingkungan kerja Muse punya gcc dan npm. `siapkan.sh` akan menyebutkan yang kurang.
