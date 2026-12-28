One thread: a robot learns to walk; its steps of learning must not be too large. Colors: gray = old policy, blue = new policy, green = good / PPO, red = bad.
s00 title -> how can practice be safe?
s01 the walking robot, points, the policy -> how big should each step be?
s02 same robot twice: small steps, a step too large (falls) -> how to keep steps safe?
s03 two older ways as two panels -> could one method have both good sides?
s04 the panels stay, their good sides move into a PPO box -> it starts by judging every move
s05 the robot and a flag "expected": beyond it = above zero, before it = below zero -> how do we measure the change of the policy?
s06 bars: how often is the good move picked, before and after; new / old = ratio -> what do we do with the ratio?
s07 chart ratio x advantage, dot runs up without end -> where's the brake?
s08 same chart, the line bends flat (Figure 1, left) -> what about a bad move?
s09 same chart for a bad move (Figure 1, right), full penalty on the wrong side, always the lower score -> how much work is that in code?
s10 four lines of code, one by one, large -> when does the robot use it?
s11 the rounds (Algorithm 1) -> does it really need the brake?
s12 Table 1 bars -> is a limit the only way?
s13 a penalty as an elastic band -> how does PPO do against other methods?
s14 three REAL curves traced from Figure 3 (fig3.json, from the vector drawing in the PDF), one of them lost -> something harder?
s15 the running human -> something very different: games?
s16 Table 2: wins at fast learning, loses at the end, but simpler
s17 in short
Left out: advantage formula, network sizes, fixed penalty results, hyperparameters.
