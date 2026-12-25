# Analisis referensi + uji hero Matahari · 25 Des 2026

Pilihan pemilik: A uji hero 10 detik versi kita, lalu B catat ke GitHub untuk Claude.

## Bedah referensi @starlitpines.11

Reel DhL5vDoi-mg, "The Sun up close, with the whole solar system lined up beside it".
Saat diunduh 11.981 suka, 111 komentar. Terukur 10,05 detik, 1080x1920, 24fps,
VP9+AAC 44,1 kHz, 1,71 MB, bitrate video ±1,26 Mbps, -14,0 LUFS, peak -1,1 dBFS.
Satu shot utuh, kamera sangat pelan, tanpa teks/subtitle/label/voiceover, musik saja
84,7 BPM. Vonis mentah alat tidak dilaporkan: sesudah cek visual paling konsisten
gambar/video AI generatif atau render 3D bertekstur foto yang digerakkan pelan,
bukan rekaman kamera dan bukan data observasi berskala (UNVERIFIED).

Kenapa terasa mahal: satu gambar hero memenuhi frame sejak frame 0; terang hangat
(kecerahan rata-rata frame ±68,6-72,5, banding produksi kita orbit Bumi v6 5,7,
galaksi kit v2 13,0, black hole v6 20,2, solstis 14,9 — jadi 3,5-12x lebih terang);
tekstur permukaan plasma; glow korona dan planet berbayang panjang memberi kedalaman;
palet oranye-emas melawan hitam-biru; gerak sangat pelan cocok loop; caption yang
bekerja (lane visual hero pendek + caption edukasi).

Kelemahan referensi: skala tidak jujur (planet sebesar itu berbaris rapi di samping
Matahari adalah ilustrasi), tanpa sumber, tanpa penjelasan. Yang diambil rasa
kualitasnya, bukan komposisi atau klaimnya. Footage/musik/teks kreator tidak dipakai ulang.

Gap kita bukan resolusi/fps/bitrate (kita 1080x1920 60fps, file final lebih bersih,
ada narasi dan label sumber) melainkan tiga hal visual: kecerahan, tekstur permukaan,
cahaya/bayangan.

## Uji hero versi kita (Muse, 25 Des 2026)

Rancangan sendiri, tanpa menyalin reel referensi dan tanpa tekstur foto:
Matahari besar kiri-tengah bertekstur prosedural noise FBM berlapis (granulasi +
limb darkening, tiga fase permukaan di-crossfade pelan), korona streak + glow,
cakram 42.000 partikel menyapu ke kanan-bawah, empat planet bola berarsir dari arah
Matahari dengan bayangan panjang, bloom dua lapis, kamera zoom-out sangat pelan
1,07 ke 1,0 dengan pan halus, label kecil SIMULASI • TIDAK BERSKALA, tanpa narasi,
musik pad sintesis sendiri. Kode numpy/PIL di venv-render, tanpa kredit AI.

Terukur: 10,00 detik, 1080x1920, 60fps, H.264+AAC 48 kHz mono, 5.388.118 byte,
bitrate total ±4,31 Mbps, loudness -14,2 LUFS, true peak -1,5 dBTP.
Kecerahan rata-rata frame utuh 65,0-70,8 sepanjang video; zona gambar y650-1240
106,5-115,4 (target >=40-60 tercapai, bahkan di atasnya karena Matahari memenuhi
zona itu). Thumbnail lebar 90 px kecerahan rata-rata 67,7 — tidak terbaca hitam.
Versi pertama terlalu terang/washed (frame utuh 102-107, tepi sprite korona terlihat
sebagai pita) dan sudah diperbaiki sebelum hasil ini.

Kelemahan jujur uji ini:
- Tekstur permukaan masih lembut seperti awan oranye, granulasi halus plasma belum
  sepadat referensi fotorealistik. Langkah berikut: noise frekuensi lebih tinggi
  dengan kontras lokal, atau tekstur Matahari domain publik NASA/SDO sebagai bahan
  sah di dalam simulasi berlabel (keputusan pemilik soal gaya).
- Sinar korona masih terlalu teratur/berirama; perlu variasi sudut dan panjang.
- Planet dan cakram partikel relatif kecil/redup di kanan bawah; bayangan planet
  terbaca samar. Komposisi hero menang, cerita cakramnya belum.
- Belum ada headline/pertanyaan identitas; ini uji lane hero tanpa narasi, bukan
  episode. Untuk episode tetap pakai pelajaran banding solstis: frame 0 headline
  besar, pertanyaan identitas depan-belakang, tiga bayaran, label sumber.

Usulan standar QC berikutnya: ukur kecerahan rata-rata frame dan zona gambar tiap
render, target frame utuh jangan di bawah ±35-40 untuk episode hero/simulasi terang,
cek thumbnail 90 px tidak terbaca hitam. Angka target final menunggu Claude/pemilik.

Berkas uji lokal Muse: uji-hero-matahari-10s.mp4 + render_hero.py
(~/workspace/proactivity/uji-hero-matahari-25des/), belum di-push sebagai video;
catatan ini yang di-push sesuai pilihan B.
