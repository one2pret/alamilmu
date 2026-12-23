#!/bin/bash
# Pasang sekali. Butuh: python3, gcc, ffmpeg, npm.
set -e
cd "$(dirname "$0")"
for p in python3 gcc ffmpeg npm; do command -v $p >/dev/null || { echo "BELUM ADA: $p"; exit 1; }; done
pip install --break-system-packages -q numpy scipy soundfile pyloudnorm cairocffi opencv-python-headless fonttools brotli pocketsphinx
gcc -O3 -march=native -ffast-math -shared -fPIC partikel.c -o partikel.so -lm
T=$(mktemp -d); (cd "$T" && npm pack @fontsource/barlow @fontsource/barlow-semi-condensed @fontsource/anton --silent >/dev/null && for f in *.tgz; do mkdir "${f%.tgz}"; tar xzf "$f" -C "${f%.tgz}"; done)
python3 - "$T" <<'P'
import sys,glob,os
from fontTools.ttLib import TTFont
os.makedirs(os.path.expanduser('~/.fonts'),exist_ok=True)
for fam in('barlow','barlow-semi-condensed'):
    for w in(600,700):
        f=TTFont(glob.glob(f'{sys.argv[1]}/fontsource-{fam}-[0-9]*/package/files/{fam}-latin-{w}-normal.woff2')[0]);f.flavor=None
        n=fam.replace('-','')+str(w)
        for r in f['name'].names:
            if r.nameID in(1,4,16):r.string=n
            if r.nameID in(2,17):r.string='Regular'
        f.save(os.path.expanduser(f'~/.fonts/{n}.ttf'))
f=TTFont(glob.glob(f'{sys.argv[1]}/fontsource-anton-[0-9]*/package/files/anton-latin-400-normal.woff2')[0]);f.flavor=None;f.save(os.path.expanduser('~/.fonts/Anton-Regular.ttf'))   # huruf sampul
P
fc-cache -f >/dev/null 2>&1 || true
echo "SIAP"
