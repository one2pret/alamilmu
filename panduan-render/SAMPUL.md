# Standar Sampul Alam & Ilmu

Berlaku untuk TikTok, Instagram Reels, dan Facebook di repo ini. **Si Penjelajah punya gaya sendiri** (karakter pendaki, Poppins, repo `si-penjelajah`), jadi jangan dicampur.

![Tiga contoh](contoh-sampul.jpg)

## Cara pakai

```bash
cd panduan-render/kit
bash siapkan.sh                    # sekali saja, sekarang memasang huruf Anton juga
python3 sampul.py contoh-heliosfer # hasil: sampul.png + sampul-cek.jpg
```

Untuk episode baru, tulis `sampul.json` di folder episode:

```json
{"pola": "cerita", "atas": ["KAMU TINGGAL", "DI DALAM"], "bawah": ["GELEMBUNG INI"], "detik": 3.0, "geser": [30, 60], "skala": 0.95}
```

- `detik`, `geser`, `skala`: momen dan posisi simulasi. Subtitle dan label video otomatis tidak ikut.
- `terang`: 1 = asli. Naikkan 1,2-2 kalau simulasi redup setelah `skala` diperbesar.
- `latar`: nama gambar 1080x1920 **tanpa teks**, kalau latar tidak berasal dari `adegan.py`.
- `sampul_gambar(x,t,k)` di `adegan.py`: tempat menggambar tanda, panah, atau siluet.

Kalau muncul `BELUM LULUS`, perbaiki dulu. Kalau `OK`, tetap **buka `sampul-cek.jpg`**: program tidak bisa menilai apakah gambarnya menarik.

## 1. Tata letak (kanvas 1080 x 1920)

| Bagian | Batas y | Isi |
|---|---|---|
| Kosong | 0-240 | Terpotong di grid 3:4 |
| Teks atas | 265-640 | Hook |
| Gambar | 650-1240 | Satu gambar utama |
| Teks bawah | 1300-1562 | Kejutan atau pertanyaan |
| Jumlah tayangan | 1572-1680, kiri | Jangan diisi |
| Kosong | 1680-1920 | Terpotong di grid 3:4 |

Teks berada di x 70-1010 dan selalu rata tengah.

## 2. Huruf

| Baris | Pola `cerita` | Pola `angka` |
|---|---|---|
| Atas 1 | 150 px putih | 122 px putih |
| Atas 2 | **196 px kuning** | **236 px kuning (angkanya)** |
| Atas 3 | - | 116 px kuning (satuan) |
| Bawah 1 | 160 px putih | 112 px putih (pertanyaan) |
| Bawah 2 | 112 px kuning | - |

- Hanya **Anton**, huruf besar semua. Tidak ada huruf kedua.
- Baris panjang mengecil otomatis. Di bawah 88 px dianggap gagal: pendekkan katanya, jangan kecilkan hurufnya.
- Garis tepi hitam 12 px dan bayangan 26 px. Jangan memakai kotak di belakang teks.

## 3. Warna

| Nama | Hex | Untuk |
|---|---|---|
| Putih | `#F7F7F2` | Teks pendamping |
| Kuning | `#FFCC38` | Kata terpenting, tanda, panah |
| Hitam malam | `#000005` | Langit dan peredup |

Warna lain hanya boleh datang dari simulasinya. Teks tidak memakai biru, hijau, atau merah.

## 4. Kata-kata

- **3-8 kata, satu pesan.** Pilih hook, angka, atau pertanyaan, bukan semuanya.
- **Pola `cerita`:** keadaan + kejutan. "Terakhir kali Bumi di sini, / dinosaurus baru muncul."
- **Pola `angka`:** angka + pertanyaan. "Kamu sedang melaju 828.000 km/jam / Kenapa tidak terasa?"
- Baca hanya teks yang tersisa di potongan 3:4. Kalimatnya harus tetap utuh.
- **Sebut bendanya.** Orang yang belum menonton harus paham apa yang panjang, cepat, atau besar. "Jakarta terpanjang" kurang, "siang Jakarta terpanjang" jelas.
- Janji di sampul harus dijawab di video, sebaiknya sama dengan kalimat pertamanya.
- Angka harus sudah lolos `VALIDASI-CLAUDE.md`. Tidak boleh lebih heboh dari videonya.
- Jangan menaruh sumber, nama akun, nomor seri, atau label simulasi. Semua itu tidak terbaca di ukuran kecil dan sudah ada di video atau caption.

## 5. Gambar

- **Satu gambar utama yang terang**, dari simulasi episode itu, bukan stok atau gambar AI.
- **Gambar membuktikan kata.** "Di sini" dan "kamu" butuh `tanda()` dan `panah()`. Benda yang disebut (dinosaurus, kapal) boleh memakai `siluet()`.
- Siluet harus gelap dengan cahaya tepi kuning dan berdiri di depan bagian yang terang.
- Maksimal satu panah. Panah berawal di dekat katanya dan berujung di bendanya.
- Jangan mengambil frame video yang sudah berisi subtitle atau label.

## 6. Daftar cek

- [ ] `sampul.py` menulis `OK`.
- [ ] Ejaan dibaca huruf demi huruf dan sama dengan NASKAH.md. Program tidak memeriksa ejaan.
- [ ] Gambar tetap dikenali kalau judulnya ditutup.
- [ ] Arah gerak dan arah gaya di gambar sama dengan isi naskah.
- [ ] Di gambar terkecil (lebar 90 px), kata kuning masih terbaca.
- [ ] Kalimat utuh di potongan 3:4.
- [ ] Tidak ada teks menabrak gambar utama atau panah.
- [ ] Berbeda jelas dari sampul sebelumnya: gambar utamanya tidak sama.
- [ ] Dibuat **sebelum** unggah. TikTok membatasi edit sampul satu kali sehari, selama 7 hari.
- [ ] Pemilik menyetujui sampulnya.

Batas 3:4 dan area jumlah tayangan diambil dari tampilan aplikasi pemilik pada 23 Des 2026. Kalau aplikasinya berubah, ubah `GRID` dan `AMAN` di `kit/sampul.py`.
