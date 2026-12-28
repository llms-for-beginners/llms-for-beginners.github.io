One thread: how does a model know where a word stands? One picture: the words dog, bites, man in four fixed places; "yesterday" pushes them one place on. blue = words, yellow = query, purple = key, green = same distance and score, red = lost or removed, orange = layer.
1. two headlines, same words -> loose words in a bag: both look the same. how does a word carry its place?
2. the words in their places; waves below give each place its own pattern. "yesterday" slides in, all patterns change, but dog and man are as far apart as before. can the model see that distance?
3. words and places stay, waves become clock hands: one step more for each place. "yesterday" slides in: all hands turn, the angle between dog and man stays. what do we turn?
4. words stay on top, two hands stay: query of man, key of dog. turned, compared, score. sentence moves back, same score. but a hand comes back to the start?
5. the same hand at ten places: 1 and 10 look alike. a clock has more hands -> a second, slower row. where does this happen in a model?
6. LLaMA, Section 2.2: added patterns removed, the two hands from 4 in each layer. 7. in short. No later papers.
