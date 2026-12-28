One thread: two towns and a surprise. Left = the sunny town, right = the half-and-half town, all the way through. Then the same surprise measures a model that plays a game.
s01 two towns, ten days each. Which weather is easier to guess? -> can we measure that?
s02 the ten days turn into two bars per weather: chance and surprise. Small chance, large surprise -> and over many days?
s03 the same ten days again, each with its surprise. The average line = entropy -> what does it say about a model?
s04 left and right stay: instead of towns, a sure and an undecided model (four moves in a game) -> training changes the chances. How do you measure how much?
s05 back to the two towns: you move from left to right with the old expectations. The extra surprise = KL divergence. Expectations slide to a fit and away again -> how does it help a model?
s06 the four moves again: old chances next to new ones, KL as one bar. Small step, too large a step -> how do you hold it back?
s07 a leash: person = old model, dog = new model, ball = reward. Goal = reward - strength x KL -> which strength?
s08 Section 4: the same leash with a target. Too far: twice as strong. Very close: half -> is a leash the best way?
s09 Section 6.1: in the paper's tests clipping scored higher (Table 1, Figure 1) -> and what about entropy?
s10 Section 5: the four moves again. The bonus for entropy keeps the others alive.
s11 in short. No other papers; numbers only on the screen.
