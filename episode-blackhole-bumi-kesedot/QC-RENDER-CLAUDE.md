# QC render: Bumi Kesedot Nggak? v1 (30 Des 2026)

- 60,80 detik, 3.648 frame, 1080x1920, 60 FPS, -16 LUFS, puncak -2,7 dBTP. Setelah ditiru kompres ulang (AAC 64 kbps): -1,3 dBTP.
- 102 kata terselaraskan dengan rekaman Muse. Gambar mengikuti storyboard, ditambah hitungan kilometer dan timbangan.
- Perubahan terang terbesar ada di pergantian ke siang (detik 42), dihaluskan 0,65 detik. Kilat di detik 2 dibuat redup.
- Belum dicek telinga: "black hole", "kesedot", "dipencet", "muter", dan musik (pemilik).

## Render ulang (dari `render-claude/`, kit terpasang dan `peta.py` pernah dijalankan)
```bash
for m in mat mat2; do gcc -O3 -march=native -ffast-math -shared -fPIC $m.c -o $m.so -lm; done
gcc -O3 -march=native -ffast-math -shared -fPIC bh/bh2.c -o bh/bh2.so -lm
(cd ger && python3 aset.py); python3 bm/aset.py; python3 kb/musik.py piano
python3 kb/film.py cek 0 5 13 18 25 33 45 50 58
bash kb/run.sh
```
