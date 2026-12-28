---
name: video-rules
description: Standing rules for the research explainer videos (one paper only, no own runs, pauses, flow, few spoken numbers)
metadata:
  type: feedback
---
Every video sticks to its title paper: no later papers or models (spoken, on slides, in small notes), and no tests or runs of our own. As few numbers as possible (spoken and on slides; explain in words, don't add number examples unasked), slides in the paper's section order, pauses after full pictures, attention score 75% or more.

Flow details the user asked for (27 December 2026, replaces the earlier "join the answer to its reason"): like a normal talk, a slide doesn't answer the previous question in its first words ("No, ...", "Not really, ..."); it talks about the slide and the answer comes out slowly. A slide ends on its own point, with no closing question or teaser ("Then it's time for a test.") before the pause; the next slide brings up its new topic in its own first sentence (the user, 27 December 2026: "trying too hard on transitions"). A rare closing question must sound like one when spoken. Never say code or a method is easy or short ("only a few lines", "just"); same content, but show how the authors achieved it. When something fails, say why. The to-do for all videos is source/TODO.md.

**Why:** the user had raised this before, and video 6 still came back with Qwen and Kimi K3 (27 December 2026).
**How to apply:** after every script change render again, and look at the finished video, not only the script. Never overwrite old videos, thumbnails or HTML pages; results go to source/rendered/, status to source/AUDIT.md and source/DONE.md. See [[voice-may-change]].

Focus (27 December 2026, from Kimi Linear): what is new in the paper gets the most time, and earlier papers only what is needed to see the problem. State the problem before the new idea, explain a term before using it, say why the next slide follows from this one, and don't skip a section of the paper without a bridge.
**Why:** Kimi Linear sounded like the Gated DeltaNet video, and its key idea got ten seconds.
**How to apply:** name the paper's key points first, then check how many seconds each one gets.
