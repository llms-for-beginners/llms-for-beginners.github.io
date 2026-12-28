#!/bin/bash
# one.sh <kind> <folder> <file>   backs up the current version, marks pauses if needed, records, renders
T="$(cd "$(dirname "$0")" && pwd)"; S="${P2V_TMP:-$HOME/.cache/paper-video-tools}"; mkdir -p "$S/batch"; cd "$T/.."; k=$1; d=$2; f=$3; b=originals-backup/before-pause-marks/$d; n=${d//\//-}
[ -e "$b/$f.mp4" ] || { mkdir -p $b; cp -p $d/script.py $d/scenes.py $d/dur.json $b/; cp -rp $d/aud $b/; cp -p "rendered/$f.mp4" "rendered/$f-cover.png" $b/; }
[ $k = marks ] && ! grep -q ' | ' $d/script.py && python3 "$T"/automark.py $d
t=$(ffprobe -v error -show_entries format_tags=title -of csv=p=0 "$b/$f.mp4")
bash "$T/go.sh" final $d "$f" "$t" > $S/batch/$n.txt 2>&1; echo "$n|$k|exit $?|$(grep -oE '^voice: .*' $S/batch/$n.txt | head -1)|$(grep -oE '^picture [0-9.]+' $S/batch/$n.txt)|$(grep -c '^FIX' $S/batch/$n.txt) FIX" >> $S/batch/done.txt
