One thread: how does a cook learn from points alone? One picture: three soups in the same three places (carrot, mushroom, fish), below them their points or their chances. yellow = points (reward), purple = chances (policy), green = up, red = down.
1. the cook serves one soup each evening, guests only give points -> serve the good one more often. a model can do that too?
2. same picture, new names: cook -> model, soups -> answers, points -> reward, how often -> policy. goal: a high reward on average, so good answers need a larger chance. how do you make a chance larger?
3. chances equal again; one evening: one soup is picked, gets points, its chance is nudged up, the others down. more points, stronger nudge. but what if every soup gets points?
4. the points become bars: all go up, even the worst. A line at the average slides in, the bars shrink to the part above or below it = advantage. can you trust one evening?
5. same line, one dot for each evening: the worst can beat the best by luck; many evenings, the average settles. how do you write all this as one rule?
6. the PPO paper, Section 2.1, Equation 1: the same three soups go through the formula: direction x advantage, averaged. Then the paper's warning: many steps with the same tries -> far too large changes.
7. in short. Only the PPO paper, no later papers.
