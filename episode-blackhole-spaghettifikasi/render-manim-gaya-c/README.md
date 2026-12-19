# Render Manim: "Diregangkan Seperti Spageti" (gaya C)

Video 9:16, 1080×1920, 30 fps, 51,46 detik, mengikuti narasi Brave `blackhole-narasi-brave.wav`.

## Font (semua SIL OFL 1.1, bebas dipakai komersial)
- Instrument Serif: label dan judul.
- Inter: subtitle dan angka.

## Cara render
1. Pasang Manim Community 0.22 (butuh Cairo dan Pango) dan kedua font di atas.
2. `manim -qh --disable_caching -o video.mp4 blackhole_gaya_c.py BlackHoleGayaC`
3. `python3 mix_audio.py x bed.wav` (suara latar buatan sendiri, tanpa musik pihak lain).
4. Campur dengan narasi dan normalkan ke −16 LUFS:
   `ffmpeg -i narasi.wav -i bed.wav -filter_complex "[1]volume=0.55[b];[0][b]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11" mix.wav`
5. `ffmpeg -i video.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart final.mp4`

## Skala
- Adegan 4: Matahari dan lubang hitam 10× massa Matahari dalam ukuran sebenarnya, lalu zoom ke jari-jari 30 km dan mundur ke 1.660 km.
- Adegan 5: Sagittarius A* (jari-jari 12,7 juta km) dengan Matahari sebagai pembanding ukuran.
- Tubuh manusia hanya tampil di kaca pembesar berlabel "kamu · diperbesar". Bilah skala ikut zoom.

## Waktu kata
Waktu kata diperkirakan dari jeda suara (tabel `CHUNKS`), lalu dibagi per panjang huruf. Kalau narasi direkam ulang, cukup perbarui `CHUNKS` dan `BLOCKS`.
