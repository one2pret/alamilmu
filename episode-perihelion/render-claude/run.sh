cd "$(dirname "$0")/.."; mkdir -p ph/seg; seq 0 149 3767 | xargs -P2 -I{} sh -c 'n={}; m=$((n+149)); [ $m -gt 3768 ] && m=3768; python3 ph/video.py render $n $m ph/seg/$(printf %05d $n).mp4'
ls ph/seg/*.mp4 | sed "s#.*/#file 'seg/#;s#\$#'#" > ph/l.txt
ffmpeg -y -v error -f concat -safe 0 -i ph/l.txt -i ph/mix-piano.wav -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k -t 62.8 -movflags +faststart ph/perihelion-v1.mp4
