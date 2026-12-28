#!/usr/bin/env bash
# Run once: installs what the videos need and records a test clip, so you can hear the voice first.
#   bash setup.sh
# Afterwards use this Python for every script:  ~/.cache/paper-video-venv/bin/python
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; E="$HOME/.cache/paper-video-venv"
need=""
command -v ffmpeg >/dev/null || need="$need ffmpeg"
fc-list 2>/dev/null | grep -i "Inter" >/dev/null || need="$need fonts-inter"
fc-list 2>/dev/null | grep -i "DejaVu Sans Mono" >/dev/null || need="$need fonts-dejavu"
if [ -n "$need" ]; then echo "Missing:$need"; echo "On Ubuntu:  sudo apt install$need libcairo2"; echo "Then run this again."; exit 1; fi
if [ ! -x "$E/bin/python" ]; then
  if command -v uv >/dev/null; then uv venv -q --seed -p 3.12 "$E"; else python3 -m venv "$E"; fi
fi
"$E/bin/python" -m pip install -q cairocffi numpy soundfile kokoro-onnx num2words pillow
"$E/bin/python" "$HERE/tts.py" test "$HOME/.cache/voice_test.wav"
echo; echo "Ready. Listen to the test clip:  $HOME/.cache/voice_test.wav"
echo "Python for the scripts:          $E/bin/python"
