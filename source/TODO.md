# To do

## Presentation style, all videos (the user's feedback, 27 December 2026)
Pattern to follow: "The first at scale" (folder v17), redone first.

- [x] The first at scale
- [x] All other videos (98, done 27 December 2026):
  1. A slide doesn't answer the last question in its first words ("No, …", "Not really, …", "Yes, …"). It talks about what's on the slide, and the answer comes out of that. 254 rewritten openings in 71 videos are prepared in todo/openings.txt.
  2. Never say that code or a method is easy or short ("only a few lines", "it's just one loop", "is that hard to program?"). Same content, but show what the authors do. Found in: dpo, fastw, gig, kimil, linattn, ppo, sparse, tf, ut, vaw, vtt, vzr, gdn1, vmg1, vmu, vsw.
  3. Not every slide ends with a question. Fewer than half do. The others end with a plain sentence that leads on. 974 slide changes in all videos have a question now.
  4. A question that sounds like a statement when spoken ("Now, do more experts help, too?") becomes a real statement.
  5. Voice: "lives", "uses", "use", "has to read" were read with the wrong sound. Fixed in say.py, so it needs only a new recording. "read" in the past still sounds like "reed" in: loopie s19, llm1 s02 s10 s14, qnext s15.
- [x] Put these rules into both paper-to-video.skill files. The checker there now reports short answers, "it's easy" wording (titles too) and too many closing questions.
- [ ] Listen to the new recordings. Nobody has heard them yet.

## Slide endings, all videos (the user's feedback, 27 December 2026)
A slide ends on its own point. No closing question or teaser before the pause ("Then it's time for a test.", "What would the others need to catch up?"). The next slide brings up its topic in its own first sentence. This replaces point 3 above.

- [x] DeepSeekMoE, Kimi Linear, What attention recalls
- [x] Both paper-to-video.skill files, with a check
- [ ] The other 96 videos, after the user has finished reviewing. A video that gets fixed during the review gets the new endings right away. The checker finds closing questions in all of them, and slide announcements in 23.
