#!/bin/bash
# get_sources.sh [papers|code|all] : downloads the papers (arXiv PDFs) and the public code the videos are based on, into source/sources/
# Files that are already there are skipped, so it can be run again.
cd "$(dirname "$0")/sources"; W="${1:-papers}"; mkdir -p papers code
if [ "$W" != code ]; then
  while IFS=$'\t' read -r id title; do
    n="papers/$id $(echo "$title" | tr -cd 'A-Za-z0-9 .-' | cut -c1-70 | sed 's/ *$//').pdf"
    [ -s "$n" ] && continue
    if curl -fsSL --retry 3 -o "$n.part" "https://arxiv.org/pdf/$id" && head -c4 "$n.part" | grep -q '%PDF'; then mv "$n.part" "$n"; echo "ok $n"; else echo "FAILED $id $title"; fi
    sleep 3      # arXiv asks for slow downloads
  done < papers.txt
fi
if [ "$W" != papers ]; then
  while read -r url commit; do
    n="code/$(echo "${url#https://github.com/}" | tr / _)"; [ -d "$n" ] && continue
    git init -q "$n" && git -C "$n" fetch -q --depth 1 "$url" "$commit" && git -C "$n" checkout -q FETCH_HEAD && echo "ok $n" || echo "FAILED $url"
  done < repos.txt
fi
