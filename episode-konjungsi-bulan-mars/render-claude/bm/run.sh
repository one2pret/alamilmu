cd "$(dirname "$0")/.."; mkdir -p bm/seg; seq 0 192 3455 | xargs -P2 -I{} sh -c 'n={}; python3 bm/film.py render $n $((n+192)) bm/seg/$(printf %05d $n).mp4'
ls bm/seg/*.mp4 | sed "s#.*/#file 'seg/#;s#\$#'#" > bm/l.txt
i=0; for m in piano kalimba; do i=$((i+1)); ffmpeg -y -v error -f concat -safe 0 -i bm/l.txt -i bm/mix-$m.wav -c:v libx264 -preset veryfast -crf 16 -pix_fmt yuv420p -c:a aac -b:a 256k -t 57.6 -movflags +faststart bm/bulan-mars-v1-$m.mp4; done
