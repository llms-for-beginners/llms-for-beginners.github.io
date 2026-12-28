#!/bin/bash
# fin.sh v1 file "Title" : render, thumbnail, page
export VOICE_DIR=/home/stickbot/Downloads/research-videos/source/voicehq; cd /home/stickbot/Downloads/research-videos/source/math/$1; O=/home/stickbot/Downloads/research-videos/source/outputs/math; f=$2
python3 /home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts/make-video.py final $f.mp4 "$3" 2>&1 | tail -3; [ -f $f.mp4 ] || exit 1
D=$(python3 -c "import subprocess;d=int(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','$f.mp4']).split()[0]));print(f'{d//60}:{d%60:02d}')")
ffmpeg -y -loglevel error -i $f.mp4 -frames:v 1 -vf scale=640:360 -q:v 3 ../math-thumbs/$f.jpg; cp ../math-thumbs/$f.jpg $O/math-thumbs/; cp $f.mp4 $O/; cp $f.mp4 ../
cd ..; python3 -c "
import json,os;j=json.load(open('vids.json')) if os.path.exists('vids.json') else {};j['$f']='$D';json.dump(j,open('vids.json','w'))"
python3 build.py; cp index.html $O/math-behind-it.html; echo "$f $D"
