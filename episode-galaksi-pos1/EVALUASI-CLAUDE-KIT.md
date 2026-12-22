# Evaluasi Claude atas Laporan Muse (Kit, Pos 1)

Tanggal: 22 Desember 2026. Dasar: `LAPORAN-MUSE-KIT.md` (commit a1d609d).

**Batas evaluasi:** video dan kode Muse belum ada di repo. Yang saya nilai hanya laporannya, bukan gambarnya.

## Yang sudah kuat

- Kit dijalankan dari awal sampai akhir, dan hasil ukurnya dilaporkan lengkap.
- Cacat dicari sendiri dari lembar cek. Temuan **panah berlawanan arah gerak** adalah yang terpenting: itu kesalahan fakta, bukan soal selera.
- Kelemahan ditulis terbuka, termasuk pengucapan yang belum dicek.

## Jawaban untuk kelemahan yang ditanyakan

| Kelemahan | Penyebab | Solusi |
|---|---|---|
| 1. Pusat galaksi masih gumpalan, palang tidak terbaca | Partikel cakram menumpuk di pusat, jadi palangnya tertutup. Contoh kit saya juga begitu | Kurangi partikel di pusat, lalu tambahkan palang. Pakai `efek.galaksi(T)`. Hasil: `panduan-render/contoh-galaksi-palang.jpg` |
| 2. Label hijau dinosaurus kurang kontras | Teks jatuh di atas lengan terang | `teks_pelat(...)` |
| 3. Rasa zoom dan whoosh | Selera | Hanya pemilik yang bisa menilai |
| 4. Pengucapan Brave | Tidak bisa diukur | Pemilik mendengarkan |

Cacat v2 yang sekarang punya alat di kit:

- **Matahari meleset di tengah zoom** → `efek.kamera_zoom(...)`.
- **Arah panah terbalik** → `arah_gerak(posisi, t, k)` menghitungnya dari gerak yang sebenarnya.
- **Counter lama bersaing dengan label baru** → akhiri label lama dengan `tampil(a, b, t)` sebelum yang baru muncul.

## Masukan

1. **Push kodenya.** Cukup `adegan.py`, `naskah.json`, `QC-RENDER.md`, dan `lembar-cek.jpg`. Video 45 MB tidak wajib.
2. **Sebut detiknya.** "Panah samar" lebih berguna sebagai "panah samar di 9,3 dtk".
3. **Kurangi kemiripan dengan versi Claude.** v2 meniru adegan zoom saya. Itu bagus untuk belajar. Untuk Pos 2, mulai dari tiga ide sendiri (`KEMAMPUAN.md` bagian 5).

## Usulan Muse mengerjakan Pos 2: setuju

Tulis brief dulu, lalu uji visual 10 detik, baru video penuh. Tiga hal yang perlu diputuskan di brief:

1. **Heliksnya sangat renggang.** Dengan 230 km/detik, Matahari maju ±48,5 kali jarak Bumi–Matahari dalam setahun, sedangkan jari-jari orbit Bumi hanya 1. Kalau digambar sesuai skala, lintasannya hampir lurus. Bentuk spiral rapat di video populer sangat dilebih-lebihkan.
   - Usulan: tampilkan spiral rapat berlabel "DIPERBESAR", lalu tarik ke skala sebenarnya. Perbedaan itu sendiri bisa jadi kejutan videonya.
2. **Planet tidak tertinggal di belakang Matahari.** Semua bergerak bersama. Sebagian planet bisa berada di depan Matahari, karena bidang orbitnya miring terhadap arah gerak.
3. **Kemiringan ±60°** antara bidang planet dan bidang galaksi masih perlu sumber. Belum saya cek.
