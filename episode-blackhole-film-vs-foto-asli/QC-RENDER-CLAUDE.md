# QC render: film vs foto asli v1 (30 Des 2026)

- 66,80 detik, 4.008 frame, 1080x1920, 60 FPS, -16 LUFS, puncak -2,9 dBTP. Setelah ditiru kompres ulang (AAC 64 kbps): -2,2 dBTP.
- 119 kata terselaraskan dengan rekaman Muse. Gambar mengikuti storyboard yang disetujui, ditambah garis pembatas yang bergeser.
- Lompatan kecerahan terbesar antar frame 3,6/255 (transisi geser). Frame akhir menyambung ke frame awal.
- Kredit EHT Collaboration tampil setiap foto muncul.
- Belum dicek telinga: "black hole", "Interstellar", "merinding", "oranyenya", dan musik (pemilik).

## Render ulang (dari `render-claude/`, kit terpasang dan `peta.py` pernah dijalankan)
```bash
for m in mat mat2; do gcc -O3 -march=native -ffast-math -shared -fPIC $m.c -o $m.so -lm; done
gcc -O3 -march=native -ffast-math -shared -fPIC bh/bh2.c -o bh/bh2.so -lm
(cd ger && python3 aset.py); python3 bm/aset.py; python3 bh/musik.py piano
python3 bh/film.py cek 0 6 10 13 22 31 43 50 57
bash bh/run.sh
```
