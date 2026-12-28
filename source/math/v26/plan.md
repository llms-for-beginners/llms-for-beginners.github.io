One thread: how can a model learn from "I like this one better"? One example: two answers about a crying baby, A (green, better) and B (red, worse), always in the same places on the left. purple = reward model and chance, orange = the model, gray = its copy, yellow = gap and beta.
1. eye doctor: a grade is hard, one or two is easy -> the two lenses become two answers = preference pair. how does a model learn from a choice?
2. the pair stays; a reward model gives scores; the gap goes through a curve = chance; loss when people picked otherwise. what are the scores for?
3. practice loop with the reward model; the trap (high score, bad answer); all steps in a row: long way. can it learn from the pairs directly?
4. same row, two steps crossed out = DPO. the pair again: how likely is each answer, now and in the copy = gain. what does training do with the gains?
5. same bars move, a gap opens; same curve, same loss as in 2. how far may the model move away from the copy?
6. dog on a leash: beta. how does the paper draw it?
7. the DPO paper, Figure 1: the long way above, the direct way below, and the result of Section 6.2. 8. in short. Only 2305.18290.
