#!/bin/bash
# redo.sh folder file "Title" : render again a video that is already in the page; new length and thumbnail
cd $1; export VOICE_DIR=/home/stickbot/Downloads/research-videos/source/voicehq; f=$2; G=/home/stickbot/Downloads/research-videos/source/guide; O=/home/stickbot/Downloads/research-videos/source/outputs
python3 /home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts/make-video.py final $f.mp4 "$3" 2>&1 | tail -3
[ -f $f.mp4 ] || exit 1
D=$(python3 -c "import subprocess;d=int(float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','$f.mp4']).split()[0]));print(f'{d//60}:{d%60:02d}')")
ffmpeg -y -loglevel error -i $f.mp4 -frames:v 1 -vf scale=640:360 -q:v 3 $G/guide-thumbs/$f.jpg; cp $G/guide-thumbs/$f.jpg $O/guide-thumbs/; cp $f.mp4 $O/
python3 -c "
import json,os;p='$G/redo.json';j=json.load(open(p)) if os.path.exists(p) else {};j['$f']='$D';json.dump(j,open(p,'w'))"
cd $G; python3 app.py; cp index.html $O/ai-at-scale-guide.html; echo "$f $D"
