# The 1-minute preview

A preview makes someone want to know more. It gives the ideas, not the details. A viewer who has never read a paper should be able to say afterwards: "I get what the problem was, and what they did about it."

## 1. Find the story before touching code
Read the abstract, introduction, the text around the main diagram, how it was trained, the **case studies** and the conclusion. Skim the rest. Then write `plan.md` with these six numbered answers, in words you'd use with a friend who works in a shop. The checker wants this file.

1. **The question.** What did people want that didn't work well? ("An AI that can stay on one job for hours.")
2. **The problem.** What goes wrong, as something you can picture?
3. **The 2 or 3 big ideas.** One line each: *everyday comparison* → *what it makes possible*. ("It keeps notes instead of rereading. So long jobs don't slow it down.")
4. **One thing it actually did.** A real job from the paper, with a beginning and an end: something built, solved or found. Not a score, not a speed.
5. **The honest limit** the paper states.
6. **What I leave out,** and why.

**How to pick the ideas.** For each candidate ask: "Would a viewer miss it when I say the answer to question 1?" If not, it goes to line 6, even if it has its own section in the paper. An idea you can only explain with a second idea is a detail. Cover both how the thing is built and how it learned, if the paper covers both.

A long report has dozens of parts. A preview with three clear ideas beats one that names nine.

## 2. Concept first, detail last or never
This matters more than anything else.
- Open with the question or problem, not with the size of the model.
- Say **what an idea does for you** before its name. "It takes notes as it reads, instead of rereading everything. The paper calls this Delta Attention." Never the other way round. Many names can simply be left out.
- One idea per scene. Each scene follows from the one before: problem → idea → what that makes possible → next idea.
- **Comparing two things?** Say what both share and what differs, in the labels too ("both repeat their steps; one looks nearby, one sees everything"). A rival drawn without what it shares misleads.
- No formulas, no benchmark tables, no result charts (if the honest limit can only be shown as a trend, one tiny chart without numbers is fine), no layer counts, no lists of components. At most 3 or 4 numbers, and only ones a listener can picture ("only 16 of 896 experts wake up for a word").

| Weak: details first | Good: idea first |
|---|---|
| "It sped up a chip routine from 284 to 114 milliseconds." | "Left alone for two days, it designed a small chip." |
| "It holds 896 experts." | "It's huge, so it only wakes the few parts it needs. For each word, that's 16 out of 896." |
| "Kimi K3 is a 2.8T MoE with KDA, AttnRes and LatentMoE." | "How do you build a model that can work on one task for hours?" |
| "KDA uses a channel-wise forget gate at a 3:1 ratio." | "Rereading everything for each new word is slow. So this model keeps notes as it reads." |
| "It achieves 88.3 on Terminal-Bench 2.1." | "It comes close to the best closed models, but doesn't beat them overall." |

(Those lines show the style. Write your own from the paper.)

## 3. Write the script: 130 to 170 words
- 6 to 8 scenes: title, problem, 2 or 3 idea scenes, how it fits together, closing. 1 or 2 lines each, about 20 to 25 words a scene.
- **Whole thoughts, linked together.** Each line says who does what and why it helps, and starts from the line before: "so", "but", "then". Never a list of parts ("Longer texts, taller stacks, more experts") or a fact with no reason ("Every fourth part looks at everything").
- **The friend test.** Read each line to someone who has never heard of the field. If they would ask "what's a layer?" or "why should I care?", rewrite it. If an idea needs two unknown words to explain, it's a detail: leave it out, even if the paper makes much of it. Tell the person in the chat which headline idea you dropped.
- Turning a measurement into plain words often changes its meaning. If you can't say it exactly in everyday words, leave it out.
- Everyday stand-ins: layer → step or stage; attention → looking back; parameters or weights → what it has learned, what it must store; token → word or piece of a word; inference → using it; training with rewards → practice; policy → a version of the model.
- The checker stops words from the field, in speech and on screen. If one truly can't be avoided, explain it in the same line and list it in `script.py`: `KEEP={'token'}`.
- Short spoken sentences, 20 words at most. Everyday words. Read it aloud in your head.
- Tell the thing itself. Never "in this video", "we'll look at", "let's explore", "thanks for watching".
- Only what the paper says, and no stronger than the paper says it. "Many of these ideas", not "all", if it is many. Say where it still falls short if the paper does.
- Title line: the question the paper answers, in one breath.

## 4. Draw each idea, don't label it
Turn the sound off: the picture alone should show the idea. **A row of boxes with words in them is a slide, not a picture.** Use at most two such scenes. Better:
- show the **thing happening**, with movement from the first second to the last
- keep one color for one meaning in the whole video: 4 or 5 colors at most, gray for "before" or "others", green or ✓ only for success (the accent of a chapter in `kit.SEC` is the color of its idea)

Ready pictures in `scripts/blocks.py`. Combine them, and draw your own from `box`, `line` and `dot` when none fits:

| To show | Use |
|---|---|
| text or work piling up | `pages(...)`, `pile(...)` |
| looking back at everything | `pages(...)`, then an `arrow` from the new word to each sheet |
| notes, a short memory, a summary | `notebook(..., rewrite=6)`: new lines, same size |
| only a few of many are used | `awake(896,56,...,k=16,rounds=3)` |
| writing, testing, trying again | `codecard(..., bad=1)`, then ✗, then a card without `bad`, then ✓ |
| teachers, experts, users | `person(...)` |
| knowledge or data passing on | `stream(p,q,...)` |
| time passing, a long job | `progress(...)` |
| open against closed | `lock(..., open_=True)` |
| a computer chip, something being built | `chip(x,y,w,h,t,t1)` |
| something chosen, finished or failing | `recolor(...)` |
| before and after | `two(...)`, and draw inside the panels |
| two pictures in one scene | `with until(b[1]):` around the first |

If the paper's best example is a photo, redraw it as a simple cartoon and write "drawing" beside it. Never paste or imitate the real picture.

Every scene:
- fills the area (x 90 to 1830, y 200 to 900) and has at most about 12 words on screen
- has its first part on screen at `t=0.1`, before the voice starts, and something new or moving every 2 to 3 seconds
- ends on its strongest picture: whatever faded out before the end no longer counts
- finishes every movement before it ends. A line under 3 seconds can carry only one reveal
- ties each part to the spoken word with `cue(line, 'word')`. Don't guess seconds.

The first slide is `title_slide(...)`: a plain question as the title, the paper's real title, team, date and link. It is fully drawn at frame 1, with no `cue()` or `al()`. The last is `closing(...)` with the paper link. Give it its own scene and line, or it flashes by. `closing()` leaves the bottom corners free: repeat the small pictures of your ideas there, so the end is a picture too.

Movement must go through `ez()` or a block that takes `t`. A plain `if G.T > 3` looks right on a still but is skipped in the final video.

Two examples:
- `references/preview_example_kimi/` (Kimi K3, 68 s) is the one to match: a plan, one idea per scene, and pictures that move. Study how its script goes from the question to the ideas to one real job. Don't reuse its pictures for a paper where they don't fit.
- `references/preview_example/` is an approved short history on another topic. Copy its plain words and how one scene leads to the next. Don't copy its many labelled boxes, its names and years, or its length: it runs 100 s because it covers five years. Yours is 50 to 70 s, with more pictures.

## 5. Make, look, repair
```
python3 $SK/scripts/make-video.py quick          # wording and layout, before recording
python3 $SK/scripts/make-video.py check          # records the voice, reviews, draws sheet0.jpg ...
```
Repair every FIX. Then **open each sheet and look at every picture**, one by one. The checker can't see whether a picture is clear. They show a moment every 1.4 seconds, so you see how each scene builds. For each ask: could I guess the idea with the sound off? Is anything cramped, tiny, crossing, off-center, or empty? Is this a slide full of labels? Repair and run `check` again. Expect 3 rounds.

## 6. Rate it before rendering
Watch the sheets as a stranger would, and write one sentence per scene on what a stranger would take from the picture alone. Then give points. Makers rate their own work about 10 to 20 points too high, so take 10 off. **Under 80 you're not done:** improve the weakest row and check again, up to 3 more times. Then deliver, and tell the person what is still weak.

| Low row | Try this |
|---|---|
| Concepts first | delete the scene that answers no part of the title question; rewrite its neighbors with "so" and "but" |
| Pictures | take the scene with the most words on screen and redraw it with one picture and one label |
| True to the paper | look up each line again; weaken or cut what you can't point to |
| Flow | read only the first words of each line in a row: do they tell a story? |
| Clean look | make the main picture bigger, move it to the center, remove a third of the parts |
 Passing the checker is where judging starts, not where it ends.

Before you rate, answer: does the first idea come before any number or name? Is every scene needed for the question on the title slide? Is there a real job it did? Is any scene mostly labels?

| | Points |
|---|---|
| **Concepts first**: problem, then ideas, in plain words; names and numbers come after the idea, or not at all | 35 |
| **Pictures show the idea**: understandable without sound, not slides of labels | 25 |
| **True to the paper**: every claim is in it, nothing stronger, one honest limit | 15 |
| **Flow and timing**: each scene leads to the next, parts appear as they are spoken | 10 |
| **Clean look**: readable, filled, centered, no collisions, one meaning per color | 10 |
| **Rules**: 50 to 70 s, no field jargon, title on frame 1, links, no filler phrases | 5 |

Then render: `python3 $SK/scripts/make-video.py final <short-name>-preview.mp4 "<paper title>"`
