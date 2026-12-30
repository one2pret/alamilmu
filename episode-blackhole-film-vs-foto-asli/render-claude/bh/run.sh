cd "$(dirname "$0")/.."; mkdir -p bh/seg; seq 0 167 4007 | xargs -P2 -I{} sh -c 'n={}; m=$((n+167)); [ $m -gt 4008 ] && m=4008; python3 bh/film.py render $n $m bh/seg/$(printf %05d $n).mp4'
ls bh/seg/*.mp4 | sed "s#.*/#file 'seg/#;s#\$#'#" > bh/l.txt
ffmpeg -y -v error -f concat -safe 0 -i bh/l.txt -i bh/mix-piano.wav -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k -t 66.8 -movflags +faststart bh/blackhole-film-vs-foto-v1.mp4
