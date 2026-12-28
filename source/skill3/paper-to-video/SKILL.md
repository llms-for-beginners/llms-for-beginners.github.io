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
- **Only what the paper says,** and no stronger. No news, other models or later events it doesn't mention: no later papers, no "what came of it" scene, even if a later paper is in the same series. No tests, timings or training runs of your own, not in the narration, on a slide or in a footnote. Small made-up numbers that explain an idea are fine: note "The numbers are an example." Don't announce something as "the key thing" unless the paper does. No "I didn't run the tests" line.
- **Plain language.** Short spoken sentences of 20 words at most. Explain a term by what it does. No "in this video", "we'll look at", "thanks for watching".
- **One color, one meaning** through the whole video. For a full video, match the colors of the paper's main diagram.
- **Redraw figures, don't paste them.** Parts appear as they are spoken.
- **The voice is always Kokoro,** the full-size model. The sound is compressed once, in `mux.py`, at 160 kbit/s. Never compress it again: a smaller copy keeps the sound with `-c:a copy`, or static becomes audible. How it works, its setup and pronunciation fixes: `references/voice.md`.
- **No long silence.** At most 3 seconds between two spoken lines, also when the slide changes. The render tools enforce it; repair every `FIX  silence`. Pauses inside a line: `references/voice.md`.

## What gets the most time, for both kinds
- **The paper's own new ideas come first.** Before writing, name the two or three key points that are new in this paper. Then add up the seconds each one gets: together they should get more time than anything else. If the paper's name could be swapped for an earlier one and the video would still fit, the focus is wrong.
- **Earlier work: only what the viewer needs to see the problem.** Tag those slides "Background", and show clearly where the paper's own work starts ("New in ...").
- **The problem before the idea.** Show what goes wrong with the old way, on the video's own example, before the new part appears.
- **Explain a word before you use it.** That includes a word that only appears in a drawing or a label. Don't add another quantity just to name it: leave it out, or show what it does.
- **Say why the next step follows.** "They changed A, and that left B open" ties two sections together. Don't skip a section of the paper without a sentence that bridges the gap.
- **Give the authors' reason for a result,** right where the result is shown.
- **Show what a result is good for.** Separate what stays the same (quality) from what is gained (cost, speed), and give the bigger gain the bigger place. A small lead is called small.

## How the slides follow each other, for both kinds
These come from the person's own review of finished videos.
- **A slide ends on its own point. The next slide brings up its own topic.** Don't close a slide with a teaser ("Then it's time for a test.", "What would the others need to catch up?", "Now the model gets larger."): after it comes the pause, and the thought hangs in the air. Put it into the first sentence of the next slide instead: "To test the idea, the authors train several small models.", "To catch up, the usual design needs larger experts." A "but" about this slide's own result may stay. A closing question is rare: a few in a video at most, only for a real "why" that the viewer has by then, and it must sound like a question when spoken.
- **Don't answer in the first words of a slide.** "Not really, because ...", "Yes, ..." or "It can." sound like a quiz. A good speaker talks about what is on the slide, and the answer comes out of it. Not "Not by itself, because the gate soon has favorites", but "The gate soon has favorites." The checker reports `answers right away`.
- **Never say that something is easy,** not in a slide title either. No "it takes only a few lines", "just two steps" or "is that hard to program?". It wasn't easy. Keep the content and show how the authors achieved it: "It starts with a score for each expert. Then it adds the noise."
- **A new topic gets its own line.** Close the old thought first, then lead over. After "So the rule helps, up to a point", asking "Is it also fast?" sounds as if speed had made it better. Say "That's how well it remembers. But in training, …" and give the line before a `PAUSE`.
- **Say why.** When something fails, fills up or gets lost, give the reason in the same slide, and do it for every method you compare, not just one. Take the reason from the paper. Before you write that the paper gives none, search all of it, the appendix too.
- **Name the real cause.** Check that the wording can't suggest a wrong one ("it fades too fast", when it's the number of words that does it).
- **As few numbers as possible,** spoken and on screen. Say it in words ("about half", "almost always"). Don't add number examples unless asked.
- **Use the paper's names** for things that are compared, not "mix 1" or "the new rule" alone. Explain the name once, then keep it.

## The tools
Everything is drawn by Python functions in the project's `scenes.py`, from the lines in `script.py`.
- `scripts/make-video.py` runs each stage: `quick` (review before recording), `check` (record, review, draw the pictures), `final out.mp4 "Title"` (**makes the finished video**: draws the frames, adds sound and chapters, checks that it plays). `final` uses only as many cores and as much memory as are free, and can be run again after a stop: finished scenes are kept. Give it time, about as long as the video itself or less, and run it in the foreground. Add `full` after `quick` or `check` for a full video.
- `scripts/check.py`, run by those, finds spilling text, collisions, empty screens, long sentences and filler words. FIX must be repaired. LOOK is for you to judge on the pictures. A clean check doesn't mean a good video.
- `scripts/blocks.py`: drawing blocks. Start `scenes.py` with `from blocks import *`. Read this short file first.
- `scripts/more.py`: more ready pictures for full videos (layer stacks, line charts, bars, formulas, cards). Use `from more import *` instead of `blocks`: it includes them.
- `scripts/kit.py`, `scripts/extra.py`: the simple shapes underneath (`box`, `text`, `line`, `dot`, `curve`, `code`, axes, bars). `ez(t)` goes from 0 to 1 at second t; `with al(ez(t)):` fades in what is drawn inside.
- `cue(line,'word')` gives the second when a word is spoken. Use it for every reveal.

# Full video

## For a full video also
- **Follow the paper's sections in order,** and never jump back to an earlier one. The checker reports `jumps back`. Every scene shows its section number, and a chapter rail runs along the top.
- **Include the key diagrams.** Always the architecture; also training and inference diagrams. Tag each scene "Paper: Figure N" or "Paper: Table N". Keep the parts, connections and direction of flow of the original.
- **No figure for a main idea? Draw one.** Many papers explain a step only in equations. Build the picture from the equations and tag it "Drawn from Equation N", so nobody takes it for the paper's own figure. Numbers alone are not enough.
- **Show the whole pattern, not one case.** If the point is "every word with every word", draw at least three words and all the lines between them. A worked example with one query and one key hides the point.
- **Few spoken numbers.** A listener needs time for each number, and the next one is already there. Say the idea in words and leave the numbers on screen. Speak a number only when it carries the point, in its own short line.
- **Give the viewer pauses.** A moment of silence with the picture still there gives time to take it in. Plan them from the start, in `script.py`: `PAUSE={'s07_0':1.2,'s07_3':2}` adds seconds after line 0 and line 3 of scene s07 (0.45 s is always there).
  - about 1 s between the steps of one picture that is being built up
  - 1.5 to 2.5 s when a picture is complete, before it goes away: longer for a full diagram, code or a table
  - none after a simple slide, or the video drags
- **Say why, not only what.** When the paper changes a step, show why the old step was there, what stands in the way, and what the change makes possible.
- **Let each slide lead to the next.** Slides that are clear one by one can still be hard to follow together.
  - Keep what the viewer already knows on screen and change one part of it: a card moves, a box slides in, a box is crossed out. Don't start from an empty slide with a new picture when the old one can change.
  - Use one example (the same words, the same small numbers) and one color per idea through all slides.
  - Repeat a short label of the main formula at the top, so it's always clear which step this is.
  - Explain a term once, then always use that same term. Don't explain again what an earlier slide has explained.
  - Show old and new side by side at the end of the change, with what is gone clearly marked.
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

Answer the five questions in `references/preview.md`, section 1, first. They hold for a full video too. Then list the paper's figures and map the key ones to scenes. Mark each main idea that has no figure: it needs a drawing of your own. Then write one line per change of slide: what stays on screen, what changes, and how the first sentence of the new slide picks up from the old one. If you can't write that line, the order is wrong or a step is missing. Tell the person what is left out.

### 4. Build
Make a project folder and copy in `template/preview/script.py` and `scenes.py`: the same files work for both kinds.

- `script.py`: scenes, each a list of (caption, spoken) lines. 2 to 5 lines a scene, about 15 characters a second.
- `scenes.py`: one drawing function per scene. The canvas is 1920 x 1080: content between y 190 and 930, captions below that. Read `scripts/kit.py` for the helpers.
- `references/moe_scenes.py` and `moe_script.py` are a full dark-theme example with diagrams and code panels (older: they use fixed seconds where you should use `cue()`). `CH`, `META` and `FIG` set the rail, pills and figure tags. Source files for code panels go in `src_code/`.
- `palette.json`: override the colors in `kit.py`. TL/TM/TEAL are the fill, outline and text shades of the paper's new idea; GR/GRB are the baseline.
- `CODE_FILE=path/to/file.py`: source for `code()`, which copies lines word for word.

Run from the project folder: `make-video.py quick full`, then `make-video.py check full`, then look at every sheet, repair, repeat, and `make-video.py final`. Never render fully before looking at the pictures.

### 5. Check
- Between slides: look at the last picture of each scene next to the first picture of the following one. Would someone new to the topic see why this comes next?
- On the stills: overlaps, labels crossed by lines, cramped text, a scene that sits nearly empty while a line is spoken.
- Every number against the paper. Values read off a chart get a "read off Figure N" note on screen.
- Narration no stronger than the evidence: say "suggests" for an indirect test, and show results that got worse as well as better.
- End with a short scene on limits the paper itself reports. Stick to what the paper says: no "I didn’t run the tests" line, on screen or spoken.
- Read the whole narration once from start to end, only for the flow: does each slide end on its own point, does the next one say in its first sentence what it is about, and does each "because" hold?
- After rendering, look at one picture per slide from the finished video, not only at the script or the stills. It decodes, the length is right, a few frames look right, and frame 1 (the saved cover image) shows the title.

### Viewer attention score
A viewer has to listen, read and look at the same time. A picture with a lot of new things needs more seconds, even if the voice is done sooner. `make-video.py check` prints a score for every picture (`make-video.py score` prints only that):

| Column | Meaning | Aim for |
|---|---|---|
| score | seconds the picture stays, divided by the seconds it needs | 75% or more. Under 68% is too fast |
| rest | seconds it stays after the last new part has appeared | 1.5 or more |
| at once | most new parts within one second | 7 or fewer |

A picture needs: the time to hear the words, plus 0.4 s for each new element, plus 0.4 s for each new word on screen that the voice doesn't say (0.2 s for a number). Parts that the viewer already knows from an earlier slide cost nothing, so building on the last picture helps the score too.

Too low? In this order:
1. **Bring the parts in one by one**, each when it is spoken. This matters most for the paper's own diagrams and for code: never show the whole drawing or all code lines at once.
2. **Take words off the screen** that the voice doesn't say, or say them.
3. **Split the line**, or explain the parts in more words.
4. **Make the pause longer** after the full picture (`PAUSE`, see above).

The weights are estimates, set with a video that a viewer found very easy to understand (most pictures there: 63 to 88%). So also look yourself: could someone new to the topic take this picture in before it goes?

### Moving projects to another computer or session
Don't pick the files by hand: a helper file that one project borrows from another is easy to miss. Run `scripts/pack.py out.tar.gz projects_folder`. It notes every file that the drawings open, packs them, unpacks them in an empty folder, and draws every scene again there. Hand it over only when it says "Every project draws all its scenes from the package alone".

To keep that easy, copy every helper file into the project folder and use paths relative to it. Say in the hand-over note what is not in the package, such as papers, voice files and finished videos.

### 6. Deliver
Send the MP4 (and the cover image only if asked) and a short note: chapter times for the figures, approximate values, anything left out or simplified, disagreements inside the paper, how the code differs, and that the synthetic voice hasn't been listened to.

For changes, edit the files, run `make-video.py check` and then `make-video.py final` again: only changed lines are re-recorded. Change the same output file.
