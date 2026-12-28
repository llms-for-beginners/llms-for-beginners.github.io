1. Old idea (1991): one network writes the weights of another while it runs.
2. Linear attention does the same: its memory is a table of key-value pairs.
3. Two problems this view shows: limited room, and no way to change a pair.
4. Two answers: spread keys into more slots; replace instead of just add.
5. A few results: memory test, changing keys, translation, language, never clearing the memory.
6. Left out: our own tests, anything about later papers, position codes, normalization details.

Slide changes, December 2026:
- Title: linear attention is explained in one sentence. An idea from 1991: two networks, drawn step by step.
- Two pairs fit, three pairs mix: the same small numbers, one step at a time.
- Four quarters, four slots: slots numbered as in Figure 1.
- Code slides: line by line, with plain words.
- How many pairs fit: 64 is a limit, first mistakes just before it; bars named by the length of the key.
- Real language: new picture of guessing the next word, then the scores. Never clear the memory: picture first, then the bars.
