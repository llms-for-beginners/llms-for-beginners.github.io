# LLMs for beginners

Explainer videos about AI papers and the math behind them, made from scripts.

**Watch them here: [meetsitaram.github.io/llms-for-beginners](https://meetsitaram.github.io/llms-for-beginners/)**. New to the math? Start with the [core concepts](https://meetsitaram.github.io/llms-for-beginners/core-concepts.html).

![Map of the papers: which paper builds on which, from the Transformer in 2017 to 2026](docs/papers-map.png)

Each box is a paper, and most have a video. Grey lines mean "builds on", and yellow lines cross into another topic.

## Where things are

- `source/<folder>/script.py`: what the voice says. `scenes.py`: the drawings.
- `source/math/v1` to `v30`: the core-concepts videos. The other folders are the paper videos.
- `source/rendered/`: the web pages and covers. The finished videos are here too.
- `source/skill3/paper-to-video/`: the paper-to-video skill, with the scripts that record, draw and check.
- `source/voices.txt`: which voice speaks which video.
- `source/tools/`: helper scripts to make videos again and to find outdated ones.
- `source/TODO.md`, `DONE.md`, `REPORT.md`: what is open, what is done and what changed.
- `source/notes/memory/`: the style rules for the videos.

## Not in the repository

Voice recordings, still pictures, old versions, the papers and their authors' code.
Recordings and pictures can be made again from the scripts.

The paths in the scripts point to `~/Downloads/research-videos/source`, so keep the folder there.
The voice and drawing tools are in `~/.cache/paper-video-venv` and must be installed again on a new computer (see the skill).
