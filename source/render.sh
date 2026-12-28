#!/bin/bash
# render.sh <folder> <name without .mp4> "Title"     example: ./render.sh linattn 1-transformers-are-rnns-explained "Transformers are RNNs"
# Records the voice if needed, checks, draws one scene per core, adds sound. The video lands in source/rendered/. Without a name it only checks.
set -e
R="$(cd "$(dirname "$0")" && pwd)"; PY="$HOME/.cache/paper-video-venv/bin/python"; [ -x "$PY" ] || PY=python3
export VOICE_DIR="${VOICE_DIR:-$HOME/.cache/paper-video-voice}"; K="$R/skill3/paper-to-video/scripts"; mkdir -p "$R/rendered/thumbs"; cd "$R/$1"
# the voice of this video comes from voices.txt (default af_heart). Recordings of another voice are kept in aud-<voice>, so switching back is quick.
export VOICE="${VOICE:-$(awk -v f="$1" '$1==f{print $2}' "$R/voices.txt" 2>/dev/null)}"; VOICE="${VOICE:-af_heart}"
old=$(cat aud/voice.txt 2>/dev/null || echo af_heart)
if [ -d aud ] && [ "$old" != "$VOICE" ]; then
  [ -e "aud-$old" ] && { echo "aud-$old is in the way"; exit 1; }
  mv aud "aud-$old"; [ -d "aud-$VOICE" ] && mv "aud-$VOICE" aud; rm -f dur.json
fi
mkdir -p aud; echo "$VOICE" > aud/voice.txt; echo "voice: $VOICE"
s=$(date +%s); "$PY" "$K/make.py" check full || echo "(read the FIX and LOOK notes above)"; "$PY" "$K/attention_score.py" || true
if [ -z "$2" ]; then echo "Only checked. Look at every sheet*.jpg in $R/$1"; exit; fi
m=$(date +%s); "$PY" "$K/make.py" final "$R/rendered/$2.mp4" "$3"
ffmpeg -y -loglevel error -i "$R/rendered/$2.mp4" -frames:v 1 -vf scale=640:360 -q:v 3 "$R/rendered/thumbs/$2.jpg"
echo "voice and check: $((m-s)) s, render: $(( $(date +%s)-m )) s"
