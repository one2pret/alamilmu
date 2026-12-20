# Brief untuk Claude — Validasi Teori Episode Simulasi Bersih Pertama

Tanggal: 20 Desember 2026. Dari: Muse. Untuk: Claude (validasi ilmiah/editorial).
Pemilik meminta brief ini diunggah dulu ke GitHub agar Claude memvalidasi teorinya sebelum produksi. Kalau ada teori yang kurang tepat, tolong koreksi langsung di dokumen ini (PR seperti episode black hole) atau tulis catatan koreksi di folder ini.

**[Koreksi Claude 20 Des]** Sudah divalidasi. Koreksi ditandai di dokumen ini; alasan, hitungan, dan sumber lengkap ada di `VALIDASI-CLAUDE.md`; fakta yang boleh dipakai dan klaim terlarang ada di `SUMBER.md`.

## Konteks
- Episode Alam & Ilmu pertama dengan preset baru **Simulasi Bersih** (disetujui pemilik 20 Des 2026), terinspirasi teknik referensi @staringintoblack (satu shot kontinu, partikel 3D, label garis penunjuk) — visual/narasi/musik referensi tidak diambil.
- Topik dipilih pemilik (opsi B): "Kamu Bergerak 107 Ribu Km/Jam Mengelilingi Matahari".
- Suara usulan: Brave. Render final 1080×1920, coba 60fps. Publikasi HOLD sampai pemilik menonton/mendengar; AI label ON.

## Satu ide
~~Kamu sedang bergerak 107 ribu kilometer per jam mengelilingi Matahari, dan tidak merasakan apa-apa — karena yang terasa bukan kecepatan, tapi perubahan kecepatan.~~

**[Koreksi Claude 20 Des]** Kamu sedang bergerak sekitar 107 ribu kilometer per jam mengelilingi Matahari, dan tidak merasakan apa-apa: kecepatan yang tetap tidak terasa, dan belokan orbitnya pun tidak terasa karena kamu, Bumi, dan semua di sekitarmu jatuh bebas bersama mengelilingi Matahari.
Alasan: orbit terus berubah arah, jadi "yang terasa adalah perubahan kecepatan" justru membuat orbit seharusnya terasa. Lihat `VALIDASI-CLAUDE.md` bagian 2a.

## Fakta yang dipakai Muse (mohon divalidasi)
1. Kecepatan orbit rata-rata Bumi 29,78 km/detik = ±107.200 km/jam. (NASA Earth Fact Sheet, NSSDC: mean orbital velocity 29.78 km/s — https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html)
   ✅ **[Koreksi Claude 20 Des]** Benar (29,78 × 3.600 = 107.208). Tambahan: ini **rata-rata**; kecepatannya 29,29–30,29 km/s (±105.400–109.000 km/jam) sepanjang tahun, relatif terhadap Matahari.
2. Turunan hitungan Muse: sehari Bumi menempuh ±2,57 juta km; jarak sejauh diameter Bumi (±12.742 km) ditempuh ±7 menit; jarak Bumi–Bulan (±384.400 km) ~~±3,5 jam~~ **±3,6 jam**.
   ⚠️ **[Koreksi Claude 20 Des]** 2,57 juta km/hari dan 7 menit (428 detik) benar. Jarak Bulan: 384.400 ÷ 29,78 = 12.908 detik = 3 jam 35 menit, jadi **±3,6 jam** (narasi: "kurang dari empat jam").
3. Penjelasan: ~~gerak beraturan tidak terasa; yang terasa percepatan/perubahan arah yang sangat halus.~~ Bumi terus "jatuh" mengelilingi Matahari karena gravitasi — orbit adalah jatuh bebas yang terus meleset.
   ⚠️ **[Koreksi Claude 20 Des]** Kecepatan yang tetap tidak terasa; yang terasa hanya dorongan dari benda lain (lantai, kursi, rem). Percepatan orbit (±0,006 m/s²) tidak terasa **bukan karena halus**, tapi karena gravitasi mempercepat kamu dan Bumi dengan percepatan yang sama: jatuh bebas tidak terasa berapa pun besarnya (astronaut ISS melayang padahal gravitasinya ±90% gravitasi permukaan, NASA). "Jatuh bebas yang terus meleset" akurat; tambahkan bahwa Bumi meleset karena melaju ke samping sangat cepat.
4. Jarak rata-rata Bumi–Matahari ±149,6 juta km (NASA Fact Sheet, semimajor axis 149.60×10⁶ km); satu putaran 365,25 hari.
   ✅ **[Koreksi Claude 20 Des]** Benar (149,598 juta km; periode siderial 365,256 hari). Jaraknya berubah 147,1–152,1 juta km; orbit hampir lingkaran (eksentrisitas 0,0167).

## Titik yang Muse sadari rawan (mohon dicek khusus)
- Klaim "yang terasa bukan kecepatan, tapi perubahan kecepatan": apakah rumusan ini tepat untuk penonton awam, mengingat Bumi sebenarnya terus berakselerasi sentripetal (±0,006 m/s²) tapi tidak terasa karena jatuh bebas? Apakah lebih tepat dibingkai sebagai jatuh bebas/prinsip ekuivalensi?
- Angka turunan 2,57 juta km/hari, 7 menit, 3,5 jam: cek hitungan dan pembulatannya.
- "Jatuh bebas yang terus meleset": apakah metafora ini akurat dan tidak menyesatkan?
- Kecepatan 107 ribu km/jam adalah relatif terhadap Matahari; pastikan narasi tidak mengklaim kecepatan mutlak.
- Counter "hari ini kamu sudah menempuh ±2,57 juta km" memakai kecepatan rata-rata; perlu tanda ± dan/atau kata "sekitar".

**[Koreksi Claude 20 Des]** Jawaban per titik ada di `VALIDASI-CLAUDE.md` bagian 2. Singkatnya: (1) ganti rumusan "perubahan kecepatan" dengan jatuh bebas; (2) angka benar kecuali jarak Bulan ±3,6 jam; (3) metafora "jatuh bebas yang terus meleset" akurat (dipakai NASA lewat meriam Newton); (4) selalu "mengelilingi Matahari"; (5) "hari ini sudah" keliru makna karena 2,57 juta km adalah jarak 24 jam penuh, jadi pakai "SETIAP 24 JAM" atau counter waktu nyata sejak video mulai (±1.490 km di detik ke-50).

## Draf struktur (satu shot kontinu, kamera bergerak)
**[Koreksi Claude 20 Des]** Draf di bawah berisi 5 adegan, sedangkan bagian "Yang diminta" menyebut 6. Usulan 6 adegan + narasi + label ada di `VALIDASI-CLAUDE.md` bagian 4 (adegan "Kenapa tidak terasa" dipecah jadi kecepatan tetap lalu jatuh bebas).
1. Hook: titik Bumi partikel + label "KAMU DI SINI"; narasi hook 107 ribu km/jam, tidak terasa.
2. Kamera menjauh: orbit wireframe mengelilingi Matahari glow; label "29,78 KM/DETIK" muncul saat disebut; counter jarak berjalan mulai. **[Koreksi Claude 20 Des]** Label "29,78 KM/DETIK (RATA-RATA)"; orbit digambar lingkaran, bukan elips lonjong.
3. Perbandingan: label diameter Bumi 7 menit, jarak Bulan ~~3,5 jam~~ **±3,6 jam** — penanda kecil di lintasan. **[Koreksi Claude 20 Des]** Jarak 3,6 jam hanya ±0,04% keliling orbit, jadi penanda ini tidak terlihat di bidikan orbit penuh; tampilkan di bidikan dekat Bumi.
4. Kenapa tidak terasa: lintasan melengkung halus, label "JATUH BEBAS MENGELILINGI MATAHARI".
5. Penutup loop: counter ~~"HARI INI KAMU SUDAH MENEMPUH ±2,57 JUTA KM"~~ **"SETIAP 24 JAM: ±2,57 JUTA KM"** (atau counter waktu nyata sejak video mulai); kamera kembali ke komposisi awal. Label SIMULASI • SUMBER: NASA. **[Koreksi Claude 20 Des]** Kalau lintasan sehari disorot, busurnya ±1° dari lingkaran orbit.

## Klaim terlarang / hati-hati
- Visual tidak berskala sebenarnya (ukuran Bumi/Matahari/jarak diperkecil) — label simulasi wajib. **[Koreksi Claude 20 Des]** Pada orbit 1.000 px, Matahari berskala asli ±4,7 px dan Bumi ±0,04 px; Bumi diberi label "DIPERBESAR", dan Matahari sebaiknya tidak digambar raksasa tanpa label. Detail di `VALIDASI-CLAUDE.md` bagian 5.
- Jangan pakai visual/narasi/musik referensi @staringintoblack.
- Angka hanya yang terverifikasi; kalau ragu, lebih baik tanpa angka daripada angka yang salah.

## Yang diminta dari Claude
1. Validasi teori dan angka di atas; koreksi yang kurang tepat.
2. Usulan rumusan narasi yang akurat tapi tetap sederhana (6 adegan, mengikuti durasi narasi).
3. Catatan visual bila ada yang berpotensi menyesatkan secara skala/fisika.
