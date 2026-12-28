# Hand-off: making the explainer videos on this PC

From the cloud chat to the local "paper to video generation" session. Sitarama asked for this work to move here, because this PC has many more cores.

## What is here
- One folder per video: `script.py` (the words), `scenes.py` (the drawings), `src_code/` (quoted code). Paper videos: `tf` = Attention Is All You Need, `linattn` = Transformers are RNNs, and so on. The title is in `s00` of each `scenes.py`.
- `math/v1` to `math/v30`: the core-concept videos 1 to 30. `math/data.py` lists them.
- `skill3/paper-to-video/scripts/`: the drawing kit these files were made with. Use this one for these folders, not the skill's own copy: small details differ.
- `qkv.py`: the cat sentence with query, key and value, used by several videos.
- The voice recordings are not here. They are made again on the first run (Kokoro, voice `af_heart`), so the voice files from the skill's `setup.sh` are needed.
- `sources/papers.txt` and `sources/repos.txt`: every paper (arXiv number, name) and every code repository (exact version) the videos are based on. `./get_sources.sh papers` downloads the PDFs, `./get_sources.sh code` the repositories (several GB), `./get_sources.sh all` both. Run `papers` once: you need them to check what a video says.
- Slide pictures are not here either. `./render.sh <folder>` without a name draws them again as `sheet*.jpg`.
- All paths point to `/home/stickbot/Downloads/research-videos/source`. Keep the folder there.

## Step 1: speed test
Run `./render.sh linattn test-linattn "Transformers are RNNs"` and tell Sitarama how long it took. In the cloud the render took 4 to 5 minutes on 2 cores. The result should look like `research-videos/1-transformers-are-rnns-explained.mp4` (6:49).

## Step 2: redo five concept videos, in this order: 6, 15, 19, 21, 22
They were marked for too many spoken numbers and weak flow between slides. Folders: `math/v6`, `v15`, `v19`, `v21`, `v22`.
**Do number 6 first, show Sitarama the slides, and wait for his OK before you render it or start the next one.**

Follow `curated-skills/paper-to-video/paper-to-video/SKILL.md`, above all its newer parts:
- Let each slide lead to the next: end with the question that the next slide answers, keep the known picture and change one part of it, one example and one color per idea.
- Few spoken numbers: say the idea in words, leave the numbers on screen.
- Viewer attention score: aim for 75% or more on every picture, at most 7 new parts at once.
- Models to copy: `linattn` (scenes s03 to s07) and `tf` (scenes s03 to s08). He liked the flow of the first one.
- Easy words, real examples, dark theme, title fully drawn on frame 1, captions at most two rows. Only what the papers say. No notes about tests. Nobody has listened to the voice until he has.
- What to fix: 6 has two topics side by side (starting weights, gates); 15 has three (gates, delta rule, state space models); 21 has two (top p, speculative decoding); 22 has two (entropy, KL); 19 has too many numbers.

To check without rendering: `./render.sh math/v6`, then look at every `sheet*.jpg` in that folder.

## Please don't
- Don't overwrite the videos, thumbnails or HTML pages in `research-videos/` or `core-concepts/`. Put results in `source/rendered/`.
- Don't run `redo.sh`, `fin.sh`, `guide/app.py` or `math/build.py`: they rebuild the pages. The cloud chat keeps those and the online copies in step.
- Don't delete anything.

## When a video is done
Leave it in `source/rendered/` with the same file name as the old one (for example `math6-residual-connections-explained.mp4`), and add a line to `source/DONE.md`: name, length, what changed. The cloud chat can read that file, and then updates the page on this PC and online.
