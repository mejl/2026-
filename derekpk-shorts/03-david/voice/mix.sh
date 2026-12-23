#!/bin/bash
# mix.sh: raw.wav (from voice.py) to voice.flac: deeper, even loudness, a little room
ffmpeg -loglevel error -y -i raw.wav -af "highpass=f=60,bass=g=4:f=110,acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=3,aecho=0.9:0.35:55|110|190:0.22|0.14|0.08,apad,atrim=0:46.4,afade=t=out:st=16.02:d=0.8,loudnorm=I=-15:TP=-1.5" -ar 48000 -ac 2 voice.flac
