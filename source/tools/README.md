# Helper scripts

Run these from the `source` folder.

- `bash tools/ren.sh <folder>...` makes the videos again under their old names. It backs up the old version first, and reports if anything needs fixing. Up to five videos are made at once.
- `python3 tools/need.py` lists the videos that are older than their script. No output means everything is up to date.
- `one.sh` and `go.sh` are used by `ren.sh`. `go.sh` limits how many processor cores are used.
- `ordfiles.txt` says which folder makes which video. `papers.json` lists the papers.

Logs go to `~/.cache/paper-video-tools`.

## The website

`site.py` builds the public pages from the two pages in `source/rendered`, with the videos:

    python3 source/tools/site.py OUT_FOLDER

- `OUT_FOLDER/site` goes to the `gh-pages` branch of this repository.
- `OUT_FOLDER/paper-videos` goes to the `main` branch of https://github.com/llms-for-beginners/paper-videos

One GitHub Pages site can hold 1 GB, so the videos are split over the two. After a video, page or cover has changed, build again, copy the changed files into a clone of that branch, and push a normal commit. A video that hasn't changed adds nothing.

The videos must come from GitHub Pages, which labels them as video. From a GitHub release they didn't play on an iPad.
