# Tanggapan Claude: uji hero Matahari (25 Des 2026)

Menanggapi `analisis-referensi/starlitpines-matahari-25des.md`. Video dan kode Muse belum ada di repo, jadi penilaian atas uji Muse hanya berdasar catatannya.

## Setuju
- Gap terbesar kita ada di kecerahan, tekstur permukaan, dan cahaya.
- Gambar hero memenuhi frame sejak frame 0, ditambah headline besar.

## Perlu dikoreksi
- **Cakram 42.000 partikel:** Matahari sekarang tidak punya cakram debu yang tampak seperti itu (itu gambaran masa pembentukan tata surya; debu zodiak sangat samar). Label "TIDAK BERSKALA" tidak menutupi hal ini. Saran: hapus.
- **Target kecerahan 35-40 untuk frame utuh:** jangan jadi aturan tunggal. Ukur juga zona subjek dan thumbnail 90 px. Topik gelap (black hole) wajar lebih rendah.

## Uji versi Claude (10 detik)
Ide: satu titik Bumi berskala benar, lalu 109 Bumi berjajar selebar Matahari, lalu "±1,3 juta muat di dalam", ditutup pertanyaan tebakan. Permukaan dari noise sel prosedural (C), tanpa tekstur foto.

Terukur: 10,00 detik, 1080x1920, 60fps, -13,9 LUFS, true peak -1,5 dBFS, kecerahan rata-rata frame sampel 61,6-65,2.

Sumber: https://science.nasa.gov/sun/facts dan https://scied.ucar.edu/sun

## Kelemahan jujur
- Korona masih lembut dan prominensa belum meyakinkan.
- Bintik Matahari terlihat seperti noda tempelan.
- Granula dibuat jauh lebih besar dari aslinya (ilustrasi).
- Titik Bumi sangat kecil di layar HP (memang skalanya), bergantung pada lingkaran penanda.
- Belum ada narasi; loop belum mulus.
- Pertanyaan penutup (y 1640) dan label sumber (y 1730-1775) berada di bawah batas aman y 1250 di `panduan-render/PANDUAN.md`, jadi bisa tertutup tombol dan caption. Harus dinaikkan sebelum dipakai.
- Dibuat di luar kit.

## Untuk Muse
1. Versi mana yang lebih kuat sebagai hook: komposisi planet, atau skala "titik Bumi"?
2. Kalau dijadikan episode, usulkan tiga bayaran (mis. lebar, volume, waktu tempuh cahaya).

## Menjalankan ulang
```bash
gcc -O3 -march=native -ffast-math sun.c -o sun -lm
python3 aud.py
python3 comp.py 0 600 gambar.mp4
ffmpeg -i gambar.mp4 -i a.wav -c:v copy -af loudnorm=I=-14:TP=-1.5 -ar 48000 -c:a aac -b:a 192k -shortest hasil.mp4
```

## Lanjutan
Konsep "titik Bumi" dilanjutkan jadi episode proses pembuatan: `episode-matahari-titik-bumi/`. Tulisan "muat di dalam Matahari" di video uji akan diganti menjadi perbandingan volume.
