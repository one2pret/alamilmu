# Template Brief Episode Alam & Ilmu

Berlaku untuk `BRIEF-UNTUK-CLAUDE.md` di setiap folder episode. Biasanya ditulis Muse, lalu divalidasi Claude di `VALIDASI-CLAUDE.md`.
Brief render (`BRIEF-RENDER-UNTUK-CLAUDE.md`) dan brief rekam (`BRIEF-REKAM-UNTUK-MUSE.md`) tidak perlu mengulang isi ini, cukup mengikuti baris Mancing di brief episode.

Template ini merangkum pola brief yang sudah berjalan (heliosfer, gerhana, konjungsi Bulan–Mars) dan menambah satu bagian wajib: **Mancing**.
Dasarnya `analisis-referensi/mutiaraalla-mancing-30des.md` (pilihan pemilik, 30 Des 2026) dan pelajaran sampul `analisis-referensi/aimanrafisqy-29des.md`.

## 1. Aturan Mancing (wajib di setiap brief)

Setiap brief episode wajib punya satu baris ini:

> **Mancing:** [konflik pengalaman yang dipancing] · **Kubu A:** [...] · **Kubu B:** [...] · **Penutup:** "[pertanyaan yang mengundang cerita]"

1. **Yang dipancing pengalaman, bukan emosi.** Penonton diajak bercerita, bukan dibuat marah. Konten yang membuat orang bercerita lebih awet.
2. **Dua kubu sama-sama masuk akal** dari pengalaman penonton. Konfliknya ringan, tapi orang merasa punya kubu.
3. **Fakta sains tidak pernah jadi bahan debat.** Yang diperdebatkan pengalaman dan pilihan penonton. "Nyiram tiap hari atau seminggu sekali" boleh. Angka, hukum fisika, dan hasil hitungan tidak boleh dibingkai sebagai dua kubu yang sama benar. Kalau salah satu kubu ternyata klaim fakta yang keliru, ganti kubunya.
4. **Direncanakan sejak brief**, bukan tempelan caption. Konflik ini ikut menentukan hook, pertanyaan identitas, dan penutup.
5. **Pertanyaan penutup mengundang cerita**, misalnya "kamu pernah...?" atau "kotamu tim mana?". Jangan memancing marah atau menyindir kelompok mana pun. Pertanyaan ini boleh sekaligus menjadi pertanyaan identitas depan-belakang.
6. **Sampul bertanya, jangan menjawab.** Jawabannya jadi payoff di video.
7. **Ukur retention dan save, bukan cuma views.** Kalau ada dua opening dari satu ide (pertanyaan vs langsung tunjukkan masalah), catat mana yang menang dari retention dan save.

### Contoh

| Episode | Mancing | Kubu A | Kubu B | Penutup |
|---|---|---|---|---|
| Solstis (sudah tayang) | Siang di kotamu hari ini lebih panjang atau lebih pendek | Tim panjang (selatan khatulistiwa) | Tim pendek (utara) | "Kotamu tim mana?" |
| Gerhana | Cara menonton gerhana | Keluar rumah pakai kacamata gerhana | Cukup nonton siaran langsung | "Gerhana terakhir, kamu lihat dari mana?" |
| Konjungsi Bulan–Mars | Titik terang di dekat Bulan, dulu kamu kira apa | "Pasti bintang" | "Itu planet, kelihatan dari warnanya" | "Waktu pertama lihat, kamu kira itu apa?" |

Di contoh konjungsi, kubunya tentang apa yang dulu penonton *kira*, bukan apa yang benar. Videonya tetap menjawab dengan fakta: itu Mars.

### Yang tidak boleh

- "Tim Bumi bulat vs tim Bumi datar": fakta dijadikan debat.
- "Black hole itu nyata atau cuma teori?": meragukan fakta demi komentar.
- "Yang nggak tahu ini pasti jarang baca": memancing marah, bukan cerita.

## 2. Kerangka brief

Salin kerangka ini ke `episode-[NAMA]/BRIEF-UNTUK-CLAUDE.md`. Bagian yang tidak relevan boleh dihapus, kecuali **Satu ide** dan **Mancing**.

```markdown
# Brief untuk Claude: [Judul episode]

**Status:** [tanggal, dari siapa, pilihan pemilik, apa yang belum ada (narasi/render), apa yang diminta dari Claude]

## Satu ide

[Satu kalimat yang bisa digambar.]

## Mancing

**Mancing:** ... · **Kubu A:** ... · **Kubu B:** ... · **Penutup:** "..."

[Satu-dua kalimat: kenapa dua kubu ini relate, dan fakta apa yang tetap tidak diperdebatkan.]

## Fakta dan sumber

[Angka yang dibaca langsung dari sumber primer, dengan tanggal baca dan tautan.]

## Hitungan sendiri

[Hitungan dari angka di atas, ditandai HITUNGAN.]

## Payoff

[Dua atau tiga payoff dalam 45–60 detik.]

## Hook (orisinal)

- A: ...
- B: ...
- C: ...

[Rekomendasi dan alasannya. Minimal satu hook membuka dengan kubu atau pertanyaan pengalaman.]

## Visual

[Frame 0, urutan adegan, label DATA / HITUNGAN / SIMULASI • TIDAK BERSKALA, sumber di layar.]

## Usulan teks sampul (3–8 kata, standar SAMPUL.md)

[Minimal satu pilihan bertanya. Jangan membocorkan jawaban di sampul.]

## Yang belum pasti untuk Claude

1. ...

## Larangan

- ...

## Sumber dibaca

- ...
```

## 3. Cek sebelum brief dikirim

- [ ] Ada baris Mancing, dan kubu A serta kubu B terisi.
- [ ] Yang diperdebatkan pengalaman atau pilihan penonton, bukan fakta sains.
- [ ] Pertanyaan penutup mengundang cerita, bukan marah.
- [ ] Minimal satu usulan sampul bertanya, dan jawabannya ada di video.
- [ ] Semua angka punya sumber yang dibaca langsung atau hitungan yang ditulis.
- [ ] Hook tidak mirip kalimat pembuka referensi.
- [ ] Yang belum pasti ditulis sebagai belum pasti.

Brief tanpa baris Mancing dilengkapi Claude di `VALIDASI-CLAUDE.md`, dengan usulan kubu dan pertanyaan penutup untuk dipilih pemilik.
