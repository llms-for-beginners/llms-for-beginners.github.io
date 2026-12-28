#!/bin/bash
# go.sh check|final <folder> [name] [title]   runs render.sh in one of 5 slots of 9 cores (overlapping, cores 0-26 only), so 5 cores and plenty of memory stay free
R="$T/.."; T="$(cd "$(dirname "$0")" && pwd)"; S="${P2V_TMP:-$HOME/.cache/paper-video-tools}"; mkdir -p "$S/batch"; mode=$1; d=$2
exec 8>$S/queue.lock; flock 8   # first come, first served
while :; do for i in 0 1 2 3 4; do exec 9>$S/slot$i.lock; if flock -n 9; then
  flock -u 8; exec 8>&-
  while [ $(awk '/MemAvailable/{print int($2/1e6)}' /proc/meminfo) -lt 20 ] || [ $(df --output=avail -BG /home | tail -1 | tr -dc 0-9) -lt 20 ]; do sleep 10; done
  o=(0 9 18 5 14); C=${o[$i]}-$((${o[$i]}+8)); cd $R; [ "$mode" = final ] && A=("$3" "$4") || A=()
  export P2V_LOCK=$S/render$i.lock TTS_THREADS=4
  exec nice -n 10 taskset -c $C ./render.sh "$d" "${A[@]}"
fi; done; sleep 2; done
