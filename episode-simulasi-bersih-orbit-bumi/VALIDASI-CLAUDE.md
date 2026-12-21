# Validasi Claude — Episode Simulasi Bersih: Orbit Bumi 107 Ribu Km/Jam

Tanggal: 20 Desember 2026. Dari: Claude. Untuk: pemilik dan Muse.
Dasar: `BRIEF-UNTUK-CLAUDE.md` (commit 177282e). Perubahan di brief ditandai **[Koreksi Claude 20 Des]**.

Tanda di dokumen ini:
- ✅ **Terverifikasi**: cocok dengan sumber yang saya baca langsung, atau hitungan saya dari angka sumber itu.
- ⚠️ **Perlu diubah**: angkanya benar tapi rumusan/pembulatannya bisa menyesatkan, atau ada yang keliru.
- 💭 **Penalaran saya**: kesimpulan fisika saya sendiri, tidak dikutip dari satu halaman. Sumber pendukungnya tetap disebut.

## Ringkasan

1. Semua angka dasar NASA benar (29,78 km/detik; 149,598 juta km; 365,256 hari).
2. Hitungan turunan benar, kecuali jarak Bumi–Bulan: **±3,6 jam (3 jam 35 menit), bukan ±3,5 jam**.
3. Yang paling penting: penjelasan **"yang terasa bukan kecepatan, tapi perubahan kecepatan"** kurang tepat untuk orbit. Bumi justru terus berubah kecepatan (berbelok). Belokan itu tidak terasa karena kamu dan Bumi **jatuh bebas bersama**, bukan karena belokannya "sangat halus".
4. Counter **"HARI INI KAMU SUDAH MENEMPUH ±2,57 JUTA KM"** keliru makna: 2,57 juta km adalah jarak dalam 24 jam penuh, bukan "sejak pagi tadi".
5. Draf struktur berisi 5 adegan, sedangkan permintaan menyebut 6 adegan. Saya usulkan 6 adegan di bawah.
6. Catatan visual: orbit hampir lingkaran sempurna, dan penanda "7 menit" dan "jarak Bulan" terlalu kecil untuk terlihat di bidikan orbit penuh.

## 1. Pemeriksaan angka

Sumber angka: NASA NSSDC Earth Fact Sheet (dibaca langsung 20 Des 2026) — https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html

| Klaim di brief | Hasil | Hitungan / catatan |
|---|---|---|
| Kecepatan orbit rata-rata 29,78 km/detik | ✅ | Fact sheet: "Mean orbital velocity 29.78 km/s". |
| = ±107.200 km/jam | ✅ | 29,78 × 3.600 = 107.208 km/jam. |
| Kecepatan itu tetap sepanjang tahun (tersirat) | ⚠️ | Fact sheet: maks 30,29 km/s (perihelion, awal Januari), min 29,29 km/s (aphelion, awal Juli) → ±109.000 sampai ±105.400 km/jam. Jadi 107 ribu adalah **rata-rata**; pakai kata "sekitar" atau "rata-rata". |
| Sehari ±2,57 juta km | ✅ | 29,78 × 86.400 = 2.572.992 km. Cek silang: keliling orbit 2π × 149,598 juta km ÷ 365,256 hari = 2,573 juta km/hari. Cocok. |
| Diameter Bumi ±12.742 km ditempuh ±7 menit | ✅ | Jari-jari rata-rata 6.371 km (fact sheet) → diameter 12.742 km. 12.742 ÷ 29,78 = 428 detik = 7,1 menit. |
| Jarak Bumi–Bulan ±384.400 km ditempuh ±3,5 jam | ⚠️ | 384.400 ÷ 29,78 = 12.908 detik = **3,59 jam ≈ 3 jam 35 menit**. Bulatkan ke **±3,6 jam**, atau di narasi "kurang dari empat jam". Jarak 384.400 km benar: setengah sumbu panjang orbit Bulan 0,3844 juta km (NASA Moon Fact Sheet, dibaca langsung) — https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html |
| Jarak rata-rata Bumi–Matahari ±149,6 juta km | ✅ | Fact sheet: "Semimajor axis 149.598 (10⁶ km)". Berubah 147,1–152,1 juta km sepanjang tahun (perihelion/aphelion di fact sheet). |
| Satu putaran 365,25 hari | ✅ | Periode orbit siderial 365,256 hari (fact sheet). "±365,25 hari" aman. |
| Percepatan sentripetal ±0,006 m/s² | ✅ | a = v²/r = (29.780 m/s)² ÷ 149,598 × 10⁹ m = 0,0059 m/s² ≈ 0,06% dari gravitasi permukaan Bumi (9,81 m/s²). Hitungan saya dari angka fact sheet. |

## 2. Jawaban untuk titik rawan di brief

### a. "Yang terasa bukan kecepatan, tapi perubahan kecepatan" ⚠️
**Masalahnya:** rumusan itu benar untuk naik mobil atau pesawat, tapi untuk orbit malah bertentangan. Bumi terus berubah arah, jadi kecepatannya (sebagai vektor) terus berubah, dengan percepatan ±0,006 m/s² ke arah Matahari. Kalau "perubahan kecepatan itu terasa", penonton yang kritis akan bertanya: kenapa belokan ini tidak terasa?

**Jawaban fisikanya** 💭: percepatan karena gravitasi tidak terasa sama sekali, berapa pun besarnya, karena gravitasi menarik setiap bagian tubuhmu, Bumi, dan semua benda di sekitarmu dengan percepatan yang sama. Semua jatuh bersama, jadi tidak ada yang mendorongmu relatif terhadap sekitarmu. Yang terasa hanya dorongan atau tahanan dari benda lain: lantai, kursi, sabuk pengaman, rem. Ini inti prinsip ekuivalensi Einstein (1907): benda yang jatuh bebas tidak merasakan beratnya sendiri.
- NASA, "What Is Microgravity?": astronaut di stasiun luar angkasa melayang "because they are in free fall", padahal gravitasi di ketinggian itu masih "about 90 percent" dari di permukaan (dibaca langsung) — https://www.nasa.gov/learning-resources/for-kids-and-students/what-is-microgravity-grades-5-8/
- John D. Norton (University of Pittsburgh), "Einstein's Pathway to General Relativity": "A body in free fall in Newtonian gravity does not feel its own weight", dasar prinsip ekuivalensi dalam artikel Einstein 1907 (dibaca langsung) — https://sites.pitt.edu/%7Ejdnorton/teaching/HPS_0410/chapters_June_6_2024/general_relativity_pathway/index.html

Jadi kecilnya 0,006 m/s² **bukan** alasan utama. Seandainya percepatannya seribu kali lebih besar, tetap tidak terasa selama semuanya jatuh bersama. Satu-satunya jejak gravitasi Matahari yang "terasa" di Bumi adalah **perbedaan** tarikannya antara sisi dekat dan sisi jauh: pasang surut laut. Tarikan pasang surut Matahari kira-kira setengah dari Bulan (NOAA, dibaca langsung) — https://oceanservice.noaa.gov/education/tutorial_tides/tides02_cause.html. Ini nyambung dengan episode black hole (gaya pasang surut), kalau mau dijadikan benang merah seri.

**Rumusan usulan untuk penonton awam:**
> Kecepatan yang tetap tidak terasa. Yang terasa adalah dorongan, seperti saat mobil mengerem. Dan belokan Bumi juga tidak terasa, karena kamu, Bumi, dan semua di sekitarmu jatuh bersama mengelilingi Matahari.

### b. Angka turunan ✅ / ⚠️
2,57 juta km/hari dan 7 menit benar. Jarak Bulan: ±3,6 jam, bukan ±3,5 jam (lihat tabel).

### c. "Jatuh bebas yang terus meleset" ✅ (dengan satu tambahan)
Metafora ini akurat dan memang dipakai NASA: meriam Newton di puncak gunung, pelurunya ditembak cukup cepat sehingga "falls completely around Earth" (NASA, *Basics of Space Flight*, bab 3, dibaca langsung) — https://science.nasa.gov/learn/basics-of-space-flight/chapter3-4. Halaman yang sama menyebut keadaan ini "properly called free fall".
Tambahan supaya tidak menyesatkan: sebut **kenapa** meleset, yaitu Bumi melaju ke samping sangat cepat. Tanpa itu, penonton bisa mengira Bumi pelan-pelan jatuh ke Matahari. Faktanya jaraknya naik-turun di antara 147,1 dan 152,1 juta km tiap tahun, tidak makin dekat.

### d. Kecepatan relatif terhadap Matahari ✅
Narasi aman selama selalu memakai "mengelilingi Matahari". Jangan pakai "kecepatanmu di alam semesta" atau "kecepatan sebenarnya". Sebagai pembanding (opsional, bukan untuk narasi utama): Matahari sendiri bergerak rata-rata ±828.000 km/jam mengelilingi pusat Bima Sakti, satu putaran ±230 juta tahun (NASA StarChild, dibaca langsung) — https://starchild.gsfc.nasa.gov/docs/StarChild/questions/question18.html

### e. Counter "hari ini kamu sudah menempuh ±2,57 juta km" ⚠️
"Hari ini ... sudah" berarti sejak tengah malam sampai saat menonton, padahal 2,57 juta km adalah jarak 24 jam penuh. Dua pilihan jujur:
1. **"SETIAP 24 JAM: ±2,57 JUTA KM"** (atau "DALAM SEHARI").
2. **Counter waktu nyata**: mulai dari 0 saat video mulai dan bertambah 29,78 km per detik. Di detik ke-50 counter menunjukkan ±1.490 km, jarak yang benar-benar ditempuh penonton selama menonton. Ini angka yang bisa diverifikasi dan menarik sebagai penutup: "selama video ini, kamu sudah menempuh hampir 1.500 km". Hitungan saya: 29,78 × 50 = 1.489 km.

## 3. Struktur: 5 adegan atau 6?
Draf struktur di brief berisi 5 adegan, sedangkan bagian "Yang diminta" menyebut 6 adegan. Usulan saya memecah adegan "Kenapa tidak terasa" menjadi dua (kecepatan tetap, lalu jatuh bebas), karena itu bagian yang paling sering disalahpahami.

## 4. Usulan narasi (6 adegan)
Untuk suara Brave. ±110 kata; dari tempo narasi black hole (±120 kata dalam 51 detik) perkiraan durasinya ±45–50 detik. Timing pasti diukur dari rekaman.

| Adegan | Narasi usulan | Label layar |
|---|---|---|
| 1 | Saat ini, kamu sedang melesat sekitar seratus tujuh ribu kilometer per jam. Dan kamu tidak merasakannya sama sekali. | KAMU DI SINI · ±107.000 KM/JAM |
| 2 | Itulah kecepatan rata-rata Bumi mengelilingi Matahari: hampir tiga puluh kilometer setiap detik. | 29,78 KM/DETIK (RATA-RATA) |
| 3 | Dengan kecepatan itu, jarak selebar Bumi ditempuh sekitar tujuh menit. Jarak ke Bulan, kurang dari empat jam. | DIAMETER BUMI ±7 MENIT · JARAK BULAN ±3,6 JAM |
| 4 | Kenapa tidak terasa? Kecepatan yang tetap memang tidak terasa. Yang terasa adalah dorongan, seperti saat mobil mengerem. | KECEPATAN TETAP = TIDAK TERASA |
| 5 | Bumi memang terus berbelok. Tapi kamu, Bumi, dan semua di sekitarmu jatuh bersama ke arah Matahari, sambil melaju ke samping cukup cepat untuk terus meleset. Itulah orbit. | JATUH BEBAS MENGELILINGI MATAHARI |
| 6 | Jadi dalam sehari, kamu menempuh lebih dari dua setengah juta kilometer, tanpa beranjak dari tempat dudukmu. | SETIAP 24 JAM: ±2,57 JUTA KM · SIMULASI • SUMBER: NASA |

Alasan pilihan kata:
- "sekitar" dan "rata-rata" di adegan 1–2: kecepatan berubah 29,29–30,29 km/s sepanjang tahun, dan orang di permukaan juga ikut berputar bersama Bumi (lihat bagian 6).
- "hampir tiga puluh" (bukan "dua puluh sembilan koma tujuh delapan"): lebih mudah ditangkap telinga; angka persisnya tetap di label.
- "kurang dari empat jam": benar (3 jam 35 menit) dan tidak perlu pembulatan yang meleset.
- "lebih dari dua setengah juta": benar untuk 2,57 juta; "dua koma enam juta" juga benar sebagai pembulatan, pilih yang lebih enak diucapkan Brave.
- Adegan 4–5 menggantikan "yang terasa bukan kecepatan, tapi perubahan kecepatan" (lihat 2a).

## 5. Catatan visual (skala dan fisika)
Dihitung dari angka NASA (Earth & Sun Fact Sheet; jari-jari Matahari 695.700 km — https://nssdc.gsfc.nasa.gov/planetary/factsheet/sunfact.html, dibaca langsung):

1. **Bentuk orbit**: eksentrisitas 0,0167 (fact sheet). Di layar, orbit Bumi harus tampak lingkaran. Elips lonjong memperkuat salah kaprah bahwa musim disebabkan jarak ke Matahari; NASA Space Place menegaskan jarak bukan penyebab musim — https://spaceplace.nasa.gov/seasons/en
2. **Skala jujur**: kalau orbit digambar 1.000 px, Matahari berskala asli hanya ±4,7 px dan Bumi ±0,04 px. Pilihan: Matahari digambar sesuai skala (titik kecil terang, jujur dan justru dramatis) dan Bumi berupa penanda + label "BUMI (DIPERBESAR)"; atau label "UKURAN TIDAK BERSKALA" setiap kali bidikan orbit penuh tampil. Jangan gambar Matahari besar di tengah tanpa label.
3. **Penanda 7 menit dan jarak Bulan**: dalam 3,6 jam Bumi menempuh ±384.400 km, hanya ±0,04% keliling orbit. Di bidikan orbit penuh penanda ini tidak akan terlihat terpisah. Tampilkan di bidikan dekat (kamera menempel Bumi), bukan sebagai titik-titik berjarak di lingkaran besar.
4. **Busur satu hari**: 2,57 juta km = ±1° dari lingkaran orbit (360° ÷ 365,256). Kalau counter adegan 6 ditemani sorotan lintasan, sorot busur ±1°, bukan seperempat lingkaran.
5. **Arah**: dilihat dari atas kutub utara, Bumi mengorbit Matahari berlawanan arah jarum jam. 💭 (pengetahuan umum astronomi; tidak saya ambil dari halaman yang dibaca di atas). Kalau ragu, cukup konsisten dan jangan memberi label arah.
6. **"Jatuh"**: panah gaya gravitasi selalu menunjuk ke Matahari, panah kecepatan menyinggung lingkaran. Jangan gambar Bumi "turun" mendekati Matahari.

## 6. Teori tambahan yang bisa dipakai (opsional)
- **Kamu juga berputar bersama Bumi** 💭: keliling khatulistiwa ÷ periode rotasi siderial = 2π × 6.378 km ÷ 23,93 jam ≈ 1.670 km/jam; di Jakarta (±6°LS) ≈ 1.660 km/jam. Hitungan saya dari angka Earth Fact Sheet. Ini juga berarti kecepatan "kamu" terhadap Matahari naik-turun ±1.700 km/jam sepanjang hari, satu alasan lagi memakai kata "sekitar". Catatan jujur: percepatan akibat rotasi (±0,034 m/s² di khatulistiwa) sebenarnya bukan jatuh bebas dan sedikit mengurangi berat kita (±0,3%), tapi karena selalu sama, tubuh tidak menyadarinya. Saya sarankan tidak dimasukkan ke narasi supaya pesan utama tetap satu.
- **Astronaut ISS**: contoh paling mudah untuk "jatuh bebas tidak terasa" (sumber NASA di 2a).
- **Pasang surut Matahari**: jejak gravitasi Matahari yang bisa diamati adalah pasang surut, sekitar setengah kekuatan pasang surut Bulan (NOAA di 2a). Benang merah ke episode black hole.
- **Bima Sakti**: Matahari ±828.000 km/jam mengelilingi pusat galaksi (NASA StarChild di 2d). Bisa jadi ide episode lanjutan.

## 7. Yang belum bisa saya pastikan
- Durasi narasi usulan (±45–50 detik) adalah perkiraan; harus diukur dari rekaman Brave.
- Arah orbit (5.5) tidak saya cek ke halaman sumber dalam pemeriksaan ini.
- Keputusan memakai counter waktu nyata atau "setiap 24 jam" ada di pemilik.
