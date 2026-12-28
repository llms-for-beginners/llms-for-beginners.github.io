#!/bin/bash
# chk.sh folder scenes... : record, check, draw ends
export VOICE_DIR=/home/stickbot/Downloads/research-videos/source/voicehq; cd /home/stickbot/Downloads/research-videos/source/$1; shift; M=/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts/make-video.py
python3 $M quick full 2>&1 | grep -E "FIX|scenes|rror" | grep -vE "spills|frozen"
timeout 550 python3 $M check full 2>&1 | grep -E "Error|scenes.py\""; rm -f e*.jpg; python3 /home/stickbot/Downloads/research-videos/source/ends.py $(python3 -c "import sys;sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts');import script;print(*[s for s,_ in script.S])" 2>/dev/null) ; ls e*.jpg
