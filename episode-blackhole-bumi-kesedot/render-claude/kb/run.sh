cd "$(dirname "$0")/.."; mkdir -p kb/seg; seq 0 152 3647 | xargs -P2 -I{} sh -c 'n={}; python3 kb/film.py render $n $((n+152)) kb/seg/$(printf %05d $n).mp4'
ls kb/seg/*.mp4 | sed "s#.*/#file 'seg/#;s#\$#'#" > kb/l.txt
ffmpeg -y -v error -f concat -safe 0 -i kb/l.txt -i kb/mix-piano.wav -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k -t 60.8 -movflags +faststart kb/bumi-kesedot-v1.mp4
