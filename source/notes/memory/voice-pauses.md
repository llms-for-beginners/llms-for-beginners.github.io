---
name: voice-pauses
description: How long the voice should pause between sentences and slides, confirmed by the user by listening
metadata:
  type: feedback
---

Pause only where a new thought starts, not after every sentence (about .45-.55 s). At a slide or section change, silence of 4 s or more is too long; stay at about 3 s or less.

**Why:** the user found am_puck and bm_fable rushed, didn't want a long pause between every sentence, and noticed a 5 s gap in DeltaNet between sections 3.2 and 3.3.
**How to apply:** am_puck and bm_fable need | and || marks in script.py and the slower speed set in tts.py. am_michael and af_heart are fine without. PAUSE in script.py comes on top of about 2 s that is always there at a slide change. Confirmed good on 27 December 2026: The Transformer (af_heart), Transformers are RNNs and Many heads (am_michael), Policy gradient (af_heart), DeltaNet (bm_fable). See [[voice-may-change]].
