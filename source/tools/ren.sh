#!/bin/bash
# ren.sh <folder>...  render these videos under their old names (the queue limits the load), then make overviews
T="$(cd "$(dirname "$0")" && pwd)"; S="${P2V_TMP:-$HOME/.cache/paper-video-tools}"; mkdir -p "$S/batch"; cd "$T/.."
for d in "$@"; do f=$(grep "^$d|" "$T"/ordfiles.txt | cut -d'|' -f2); f=${f#rendered/}; ( bash "$T/one.sh" order "$d" "${f%.mp4}"; n=${d//\//-}; [ "rendered/$f" -nt $d/scenes.py ] && [ "rendered/$f" -nt $d/script.py ] && r=NEW || r=OLD; ffmpeg -v error -i "rendered/$f" -f null - && k=decodes || k=BROKEN; echo "$d $r $k $(ffprobe -v error -show_entries format=duration -of csv=p=0 "rendered/$f") $(grep -hE '^FIX|to fix|longest silence' $S/batch/$n.txt | sort -u | paste -sd';')" ) & done; wait
