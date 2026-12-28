---
name: voice-may-change
description: Which Kokoro voice goes on which videos, decided by the user; keep pieces separate so a swap is quick
metadata:
  type: project
---
Decided on 27 December 2026: af_heart and am_michael are the good voices and go on the most cited papers. am_puck keeps about 50% of its videos (the user finds the voice slightly off), bm_fable about 60%; the rest went to af_heart and am_michael. The first video on the page (The Transformer) must be af_heart, never am_puck. One voice per concept group. source/voices.txt has the current list.

The user called am_puck "terrible" on What attention recalls (27 December 2026), so it moved to am_michael. am_michael and af_heart scripts use no " | " pause marks; take them out when switching.

**Why:** the best papers should get the best voices, with some variety on the rest.
**How to apply:** keep script.py, scenes.py, aud/ and seg/ in each folder, and time every reveal with cue(). Related: [[video-rules]], [[voice-pauses]].
