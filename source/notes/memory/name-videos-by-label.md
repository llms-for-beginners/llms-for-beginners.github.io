---
name: name-videos-by-label
description: Refer to videos by their node label on the web page, not by number
metadata:
  type: feedback
---
Call the concept videos by the label on the page nodes ("Shortcuts", "Many heads"), not "number 6".

**Why:** the user asked for this on 27 December 2026; they think in page labels.
**How to apply:** labels are in source/math/build.py (`SH`, else the name in data.py); source/AUDIT.md maps label to folder. Same idea for paper videos: use the name on the page. Related: [[video-rules]].
