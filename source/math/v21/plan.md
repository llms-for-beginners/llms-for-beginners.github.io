One thread: how does the cat's story go on? One example: "the cat saw the milk, so it ...". Main picture: a wheel, each word has a slice as large as its chance. green = drank, blue = jumped, purple = sang, gray = all other words, yellow = what is picked / the setting you turn.
1. someone tells a story, you guess; the model gives each word a chance (bars) -> which one do you take?
2. sentence and bars stay: take the highest (greedy); the word joins, new bars. always the same text, can get stuck -> how do you get variety?
3. the bars become a wheel; spin it (sampling) -> can you control how often a surprise comes?
4. same wheel plus a slider: temperature down, slices change; up, they become alike -> how does that work?
5. same wheel, with the scores in front of it: each score is divided by the temperature -> a real model knows many more words, what about them?
6. same wheel with many thin slices: nonsense. cut off the rest (top p), the others fill the wheel -> which settings does a real model use?
7. LLaMA, Section 3.5: writing programs. one try: low temperature; many tries: higher. same wheels, side by side. 8. in short.
Only the LLaMA paper (2302.13971). Top p is general background, the paper doesn't mention it, and the video doesn't say it does.
