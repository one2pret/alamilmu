# QC render: Bulan Kecil Menutup Matahari v1 (27 Des 2026)

- 63,80 detik, 3.828 frame, 1080x1920, 60 FPS, 29,5 MB, -15,5 LUFS, puncak -1,5 dBFS, geseran narasi 0,0 ms.
- 118 kata terselaraskan. Subtitle dan gerak mengikuti waktu kata.
- `periksa.py` menandai 22 bagian gelap/diam: jeda baca dan latar luar angkasa.
- Ukuran Bulan dekat/jauh memakai rasio sudut 0,548 dan 0,490 terhadap Matahari 0,533 derajat. Bulan di adegan 2 sesuai skala (1/400).
- Semua gambar dibuat dengan kode; tidak ada foto atau footage gerhana.
- Belum dicek telinga: pengucapan "nggak", "ketutup", "gerhana", dan keras efek suara (pemilik).

## Render ulang (dari `render-claude/`, kit sudah dipasang dan `peta.py` pernah dijalankan)
```bash
for m in mat mat2; do gcc -O3 -march=native -ffast-math -shared -fPIC $m.c -o $m.so -lm; done
(cd ger && python3 aset.py)
python3 ../../panduan-render/kit/suara.py ger
python3 ger/film.py cek 0 4.4 9 17 28 38 43 58
bash ger/run.sh
```

## Teaser (28 Des 2026)
14,00 detik, 840 frame, 1080x1920, 60 FPS, -15,5 LUFS. Narasi: dua kalimat pertama rekaman yang sama. Kode: `render-claude/tez/` (render 120 frame per potong seperti `ger/run.sh`).
