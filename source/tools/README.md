# Helper scripts

Run these from the `source` folder.

- `bash tools/ren.sh <folder>...` makes the videos again under their old names. It backs up the old version first, and reports if anything needs fixing. Up to five videos are made at once.
- `python3 tools/need.py` lists the videos that are older than their script. No output means everything is up to date.
- `one.sh` and `go.sh` are used by `ren.sh`. `go.sh` limits how many processor cores are used.
- `ordfiles.txt` says which folder makes which video. `papers.json` lists the papers.

Logs go to `~/.cache/paper-video-tools`.

## The website

`site.py` builds the public pages from the two pages in `source/rendered`. The finished pages are on the `gh-pages` branch. The videos they play are in the GitHub release called `videos`, so the website itself stays small.

After a video has changed, upload it again under the same name (spaces become `-`):

    gh release upload videos source/rendered/NAME.mp4 --clobber

After a page or cover has changed, build the site again and push it to `gh-pages`:

    python3 source/tools/site.py OUT_FOLDER https://github.com/llms-for-beginners/llms-for-beginners.github.io/releases/download/videos
