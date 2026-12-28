#!/bin/sh
# fin.sh <project dir> <file made there> <name on the PC>: check and stage
cd /home/stickbot/Downloads/research-videos/source/$1 && ffmpeg -v error -i $2.mp4 -f null - && ffmpeg -i $2.mp4 -af volumedetect -vn -f null - 2>&1 | grep -o 'm[a-z]*_volume.*' | tr '\n' ' '
ffmpeg -v error -y -i $2.mp4 -vf "fps=1/16,scale=480:-1,tile=4x4" -frames:v 1 chk.jpg
cp $2.mp4 /home/stickbot/Downloads/research-videos/source/guide/$3.mp4; cp $2.mp4 /home/stickbot/Downloads/research-videos/source/outputs/$3.mp4; ls -l /home/stickbot/Downloads/research-videos/source/outputs/$3.mp4
