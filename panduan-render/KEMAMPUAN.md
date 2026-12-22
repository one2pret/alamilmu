# Katalog Kemampuan Render — untuk Muse

Lanjutan `PANDUAN.md`. Isinya: apa yang bisa dibuat, kapan dipakai, dan apa yang harus dihindari.
Semua fungsi ada di `kit/infografis.py` dan `kit/efek.py`. Bentuknya: `galeri-infografis.jpg` dan `contoh-dua-episode.jpg`.

```bash
cd panduan-render/kit
bash siapkan.sh && python3 uji.py       # harus OK semua
python3 galeri.py                       # lihat semua infografis
python3 peta.py                         # sekali saja, titik peta dunia
python3 sinkron.py contoh-solstis && python3 suara.py contoh-solstis
python3 buat.py contoh-solstis cek 2.5 9 12.9 && python3 buat.py contoh-solstis render
# ulangi untuk contoh-heliosfer (di 2 inti CPU ±3,5 menit)
```

## 1. Pilih infografis dari pertanyaannya

| Pertanyaan penonton | Pakai | Pernah dipakai di |
|---|---|---|
| Mana yang lebih besar, dan seberapa beda? | `batang_banding` | Solstis: Sabang dan Rote |
| Sudah sampai mana? | `batang_maju` | – |
| Berapa bagian dari keseluruhan? | `cincin_maju` atau `rasio_titik` | – |
| Kapan terjadinya? | `garis_waktu` | Galaksi (bentuk melingkar) |
| Bagaimana berubah dari waktu ke waktu? | `grafik_garis` | – |
| Seberapa jauh, dibanding sesuatu yang dikenal? | `penggaris` | Heliosfer: 1× sampai 4× Neptunus |
| Seberapa besar angkanya? | `hitung` + `label_besar` | Heliosfer, Galaksi |
| Yang mana bendanya? | `sebut` | Solstis: Jakarta, Medan |
| Bergerak ke mana? | `arah_gerak` + `panah`, `jejak` | Galaksi |

Kalau tidak ada pertanyaannya, jangan pakai infografis.

## 2. Aturan infografis

1. **Batang mulai dari nol.** 11 j 47 m dan 12 j 45 m memang hanya beda ±8%. Jangan dibesar-besarkan; tandai selisihnya dengan `selisih=`.
2. **Tumbuh saat diucapkan, selesai saat angkanya selesai diucapkan.** Ambil waktunya dari `kata.json`.
3. **Tanda ± baru muncul saat angka berhenti.** `hitung` sudah melakukannya.
4. **Maksimal 2–3 batang.** Lebih dari itu tidak terbaca di ponsel.
5. **Warna batang = warna bendanya di gambar.** Sabang biru di peta, biru juga di batang.
6. **Gambar utama tetap ada di belakangnya.** Infografis menumpang, bukan menggantikan.
7. **Label di area terang pakai `teks_pelat`.**
8. **Jangan membuat angka.** Nilai di `galeri.py` untuk cincin, titik, dan grafik hanya contoh bentuk, bukan data.

## 3. Efek dari render sebelumnya

| Efek | Fungsi | Kunci supaya bagus |
|---|---|---|
| Gelembung tembus pandang | `efek.selubung` | Tepi terang, tengah hampir kosong. Bentuk diatur lewat `jari(theta)` |
| Angin ke segala arah | `efek.angin_radial` | Denyut radial. Tanpa pola sudut, karena akan tampak seperti galaksi |
| Sinar masuk, sebagian lolos | `efek.sinar_masuk` | `lolos=.30`. Harus terlihat ada yang lolos |
| Galaksi berpalang | `efek.galaksi` | Partikel di pusat dikurangi, bukan ditambah |
| Bumi dan peta negara | `efek.bola_bumi`, `titik_bumi` | Negara yang disorot jangan sampai putih polos |
| Zoom ke satu benda | `efek.kamera_zoom` | Benda bergerak lurus di layar, tidak meleset di tengah |
| Bintang latar | `efek.bintang` | Samar. Latar bukan tokoh |

Contoh pemakaian di luar astronomi: `angin_radial` untuk ledakan atau penyebaran, `selubung` untuk membran sel atau medan magnet, `sinar_masuk` untuk filter atau kekebalan tubuh, `bola_bumi` untuk gempa, cuaca, dan migrasi.

## 4. Pelajaran dari tiap episode

**Solstis**
- Yang berhasil: pertanyaan "kamu tim mana" didukung peta yang langsung dikenali.
- Yang kurang: Indonesia terlalu putih sampai teksturnya hilang. Di `contoh-solstis` sudah dibetulkan.

**Heliosfer**
- Yang berhasil: gelembung utuh di detik ke-0, lalu masuk, lalu keluar lagi. Penonton selalu tahu posisinya.
- Yang kurang: Jupiter dan Saturnus tenggelam di area terang. Di `contoh-heliosfer` labelnya memakai pelat.

**Galaksi Pos 1**
- Yang berhasil: angka 230 juta tahun diubah menjadi jam yang berputar.
- Yang kurang: subtitle melintas di atas lengan terang saat zoom.

**Pola yang sama di ketiganya:** gambar besar → masuk ke detail → kembali ke gambar besar. Akhir video menyerupai awalnya, jadi enak diputar ulang.

## 5. Supaya kreatif, bukan meniru

Sebelum menulis kode, buat **tiga** ide gambar yang berbeda untuk topik yang sama:

1. **Ukuran:** apa benda sehari-hari yang sebanding?
2. **Waktu:** kalau seluruh kejadian jadi satu putaran, satu hari, atau satu video, apa yang terjadi di detik mana?
3. **Sudut pandang:** kalau penonton berdiri di sana, apa yang ia lihat?

Pilih yang tetap dimengerti tanpa suara. Tulis dua ide yang ditolak dan alasannya di QC.
