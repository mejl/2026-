#!/bin/bash
# full build: sound, frames, video
set -e; cd "$(dirname "$0")"; F=${1:-/tmp/seven-days-frames}; python3 sound.py >/dev/null & P=$!; node render.js "$F" 4; wait $P
ffmpeg -loglevel error -y -framerate 30 -i "$F/%04d.jpg" -i sound.wav -c:v libx264 -preset slow -crf 15 -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -vf "scale=out_color_matrix=bt709:out_range=tv" -c:a aac -b:a 256k -shortest -movflags +faststart seven-days.mp4
