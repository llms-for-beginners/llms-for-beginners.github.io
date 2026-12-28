---
name: paper-to-video
description: Turn a research paper (PDF, arXiv link or title) into a narrated, captioned explainer video, either a 1-minute preview of the ideas or a full walk-through of its sections and figures. Use for "make a video of this paper" and "make a preview".
---

# Paper to video

Input: a paper, and optionally its code. Output: one 1080p MP4 with narration, captions and chapters. Do not stop for a format or style question: the defaults below are the person's standing choices. A request in the chat overrides them. Given several papers, make them newest first unless told otherwise, and send each when it is done.

**Two kinds.** Read the matching guide before you start:
- **Preview** (about 1 minute: "preview", "short", "teaser", "quick history"): the ideas only. Follow `references/preview.md` from top to bottom. The full-video steps below don't apply.
- **Full** (5 to 9 minutes): the steps in this file.

SK is this skill's folder. Work in a new project folder, never inside SK. Run `scripts/setup.sh` once per computer, only if `python3 -c "import kokoro_onnx, cairocffi"` fails, and then use the Python it prints in place of `python3`.

## Standing choices, for both kinds
- **Concepts first.** What it does and why anyone needs it, in everyday words. Names, numbers and details come after the idea, or not at all. Few result charts: at most one results scene unless the person asks for more. Explain the paper's math in words first; use small numbers only where words aren't enough.
- **Dark theme.** It is the default in `kit.py`.
- **Title on the very first frame,** fully drawn, with no fade. Apps use frame 1 as the thumbnail.
- **First slide:** title, team, date (month and year from the arXiv number if the paper prints none), and the paper link (and the code link if there is code).
- **Only what the paper says,** and no stronger. No news, other models or later events it doesn't mention. Don't announce something as "the key thing" unless the paper does. No "I didn't run the tests" line.
- **Plain language.** Short spoken sentences of 20 words at most. Explain a term by what it does. No "in this video", "we'll look at", "thanks for watching".
- **One color, one meaning** through the whole video. For a full video, match the colors of the paper's main diagram.
- **Redraw figures, don't paste them.** Parts appear as they are spoken.
- **The voice is always Kokoro.** How it works, its setup and pronunciation fixes: `references/voice.md`.
- **No long silence.** At most 3 seconds between two spoken lines, also when the slide changes. The render tools enforce it; repair every `FIX  silence`. Pauses inside a line: `references/voice.md`.

## How the slides follow each other, for both kinds
These come from the person's own review of finished videos.
- **A slide ends on its own point. The next slide brings up its own topic.** Don't close a slide with a teaser ("Then it's time for a test.", "What would the others need to catch up?", "Now the model gets larger."): after it comes the pause, and the thought hangs in the air. Put it into the first sentence of the next slide instead: "To test the idea, the authors train several small models.", "To catch up, the usual design needs larger experts." A "but" about this slide's own result may stay. A closing question is rare: a few in a video at most, only for a real "why" that the viewer has by then, and it must sound like a question when spoken.
- **Don't answer in the first words of a slide.** "Not really, because ...", "Yes, ..." or "It can." sound like a quiz. A good speaker talks about what is on the slide, and the answer comes out of it. Not "Not by itself, because the gate soon has favorites", but "The gate soon has favorites." The checker reports `answers right away`.
- **Never say that something is easy,** not in a slide title either. No "it takes only a few lines", "just two steps" or "is that hard to program?". It wasn't easy. Keep the content and show how the authors achieved it: "It starts with a score for each expert. Then it adds the noise."
- **A new topic gets its own line.** Close the old thought first, then lead over. After "So the rule helps, up to a point", asking "Is it also fast?" sounds as if speed had made it better. Say "That's how well it remembers. But in training, …" and give the line before a `PAUSE`.
- **Say why.** When something fails, fills up or gets lost, give the reason in the same slide, and do it for every method you compare, not just one. Take the reason from the paper; if the paper gives none, say that it doesn't.
- **Name the real cause.** Check that the wording can't suggest a wrong one ("it fades too fast", when it's the number of words that does it).
- **As few numbers as possible,** spoken and on screen. Say it in words ("about half", "almost always"). Don't add number examples unless asked.
- **Use the paper's names** for things that are compared, not "mix 1" or "the new rule" alone. Explain the name once, then keep it.
- **One example** through the whole video.

## The tools
Everything is drawn by Python functions in the project's `scenes.py`, from the lines in `script.py`.
- `scripts/make.py` runs each stage: `quick` (review before recording), `check` (record, review, draw the pictures), `final out.mp4 "Title"`. Add `full` after `quick` or `check` for a full video.
- `scripts/check.py`, run by those, finds spilling text, collisions, empty screens, long sentences and filler words. FIX must be repaired. LOOK is for you to judge on the pictures. A clean check doesn't mean a good video.
- `scripts/blocks.py`: drawing blocks. Start `scenes.py` with `from blocks import *`. Read this short file first.
- `scripts/kit.py`, `scripts/extra.py`: the simple shapes underneath (`box`, `text`, `line`, `dot`, `curve`, `code`, axes, bars). `ez(t)` goes from 0 to 1 at second t; `with al(ez(t)):` fades in what is drawn inside.
- `cue(line,'word')` gives the second when a word is spoken. Use it for every reveal.

# Full video

## For a full video also
- **Follow the paper's sections in order,** and never jump back to an earlier one. The checker reports `jumps back`. Every scene shows its section number, and a chapter rail runs along the top.
- **Include the key diagrams.** Always the architecture; also training and inference diagrams. Tag each scene "Paper: Figure N" or "Paper: Table N". Keep the parts, connections and direction of flow of the original.
- **Show the real code** beside the matching diagram, with real line numbers, if there is public code.

## Steps

### 1. Read the paper
- Get the PDF. If the shell can't reach arXiv, look for a copy in the paper's GitHub repo, or use WebFetch, or ask for the file. Use one copy throughout and note which; versions can differ.
- `pdftotext -layout`, then read all of it, appendix included. List each section's question, answer and exact numbers.
- Render every figure page with `pdftoppm` at 200+ dpi and look at it. Extracted text garbles figures.
- For exact chart values, look for the SVG figures in arXiv's HTML version, or published logs in the repo, before reading values off by eye.
- Check claims against tables. When the abstract, text and tables disagree, use the table and tell the person.

### 2. Read the code, if there is any
Clone the repo into its own folder. Find the 5 to 15 lines that do what the main diagram shows, and use those in a code panel. Don't add tests or findings of your own to the video. Tell the person in the chat if the code differs from the paper.

### 3. Plan
Usual order: title, the problem with one concrete example, the whole idea, the main diagram, one scene per step of the method, how it is trained or run, what came out (one scene), limits the paper reports, one-line summary.

Answer the five questions in `references/preview.md`, section 1, first. They hold for a full video too. Then list the paper's figures and map the key ones to scenes. Tell the person what is left out.

### 4. Build
Make a project folder and copy in `template/preview/script.py` and `scenes.py`: the same files work for both kinds.

- `script.py`: scenes, each a list of (caption, spoken) lines. 2 to 5 lines a scene, about 15 characters a second.
- `scenes.py`: one drawing function per scene. The canvas is 1920 x 1080: content between y 190 and 930, captions below that. Read `scripts/kit.py` for the helpers.
- `references/moe_scenes.py` and `moe_script.py` are a full dark-theme example with diagrams and code panels (older: they use fixed seconds where you should use `cue()`). `CH`, `META` and `FIG` set the rail, pills and figure tags. Source files for code panels go in `src_code/`.
- `palette.json`: override the colors in `kit.py`. TL/TM/TEAL are the fill, outline and text shades of the paper's new idea; GR/GRB are the baseline.
- `CODE_FILE=path/to/file.py`: source for `code()`, which copies lines word for word.

Run from the project folder: `make.py quick full`, then `make.py check full`, then look at every sheet, repair, repeat, and `make.py final`. Never render fully before looking at the pictures.

### 5. Check
- On the stills: overlaps, labels crossed by lines, cramped text, a scene that sits nearly empty while a line is spoken.
- Every number against the paper or the trace. Values read off a chart get a "read off Figure N" note on screen.
- Narration no stronger than the evidence: say "suggests" for an indirect test, and show results that got worse as well as better.
- End with a short scene on limits the paper itself reports. Stick to what the paper says: no "I didn’t run the tests" line, on screen or spoken.
- Read the whole narration once from start to end, only for the flow: does each slide end on its own point, does the next one say in its first sentence what it is about, and does each "because" hold?
- After rendering, look at one picture per slide from the finished video, not only at the script or the stills. It decodes, the length is right, a few frames look right, and frame 1 (the saved cover image) shows the title.

### 6. Deliver
Send the MP4 (and the cover image only if asked) and a short note: chapter times for the figures, approximate values, anything left out or simplified, disagreements inside the paper, how the code differs, and that the synthetic voice hasn't been listened to.

For changes, edit the files, run `make.py check` and then `make.py final` again: only changed lines are re-recorded. Change the same output file.
