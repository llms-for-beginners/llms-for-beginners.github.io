# Helper scripts

Run these from the `source` folder.

- `bash tools/ren.sh <folder>...` makes the videos again under their old names. It backs up the old version first, and reports if anything needs fixing. Up to five videos are made at once.
- `python3 tools/need.py` lists the videos that are older than their script. No output means everything is up to date.
- `one.sh` and `go.sh` are used by `ren.sh`. `go.sh` limits how many processor cores are used.
- `ordfiles.txt` says which folder makes which video. `papers.json` lists the papers.

Logs go to `~/.cache/paper-video-tools`.
