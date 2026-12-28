One question: can one block, used again and again, replace a stack of different layers? One example sentence (The cat sat down) and one task (copy a row of digits) come back.
orange = the repeated block, blue = attention and position, green = small network and good results, purple = round signal and chances, gray = the Transformer, yellow = look here, red = mistakes.
s01 word by word (repeats, slow) and all at once (fast, fixed stack). Does the fixed stack matter?
s02 yes: copying a longer row of digits. Can you have both?
s03 all words at once, one block that repeats. What does the block do?
s04 attention, then a small network; next round again. How does it know the round?
s05 two patterns are added: position and round. How many rounds?
s06 as many as you like; a normal Transformer can't. Does every word need the same number?
s07 every word stops by itself; chances add up. How does that look?
s08 an easy and a hard word. What happens to the easy one meanwhile?
s09 its result is copied; the end; only a few lines of code.
s10 the same three steps in code, one after another. Does the model use it sensibly?
s11 the story from Figure 6: more facts, more rounds. What happens in these rounds?
s12 it focuses on the facts that matter (sketch). Does this fix copying?
s13 much better on 400 digits. Does it help with language?
s14 grammar trap. A large task?
s15 translation. Where does the name come from?
s16 universal in theory. What fails in practice?
s17 long additions, stopping early in translation. s18 in short.
Left out: convolution version, decoder details, LAMBADA table, proof sketch.
