#!/bin/bash
# mchk.sh v1 : record, check, sheet of ends
export VOICE_DIR=/home/stickbot/Downloads/research-videos/source/voicehq; cd /home/stickbot/Downloads/research-videos/source/math/$1; M=/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts/make-video.py
python3 $M quick full 2>&1 | grep -E "FIX|scenes|rror" | grep -vE "spills|frozen"
timeout 550 python3 $M check full 2>&1 | grep -E "Error|scenes.py\"|cue\("; rm -f e*.jpg; python3 /home/stickbot/Downloads/research-videos/source/ends.py s01 s02 s03 s04 s05 s06 s07 s08 s09 s10; ls e*.jpg
