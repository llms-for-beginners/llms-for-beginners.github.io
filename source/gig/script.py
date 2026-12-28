from say import build
S=build([
("s00",["An agent works in many steps. How does it learn which of them were good? That's the question behind GiGPO, a paper from May 2025."]),
("s01",["An agent is a language model that acts. This one shops online. It looks at a page, clicks on something, and sees what happens. Then it takes the next step. That can go on for a long time."]),
("s02",["But often, there's only one signal, at the very end: it worked, or it didn't. So which step was good? And which one was a mistake?"]),
("s03",["A known method, GRPO, compares whole attempts. The agent tries the same task several times. If an attempt works, all its steps are praised.","If it fails, all of them are blamed. Even the good ones. It would be better to judge each step by itself."]),
("s04",["You could stop at every situation, and try many different steps from there. Then you'd see which one is best. But that takes far too much computing. The authors found a cheaper way."]),
("s05",["All attempts start with the same task, in the same place. So they often meet the same situations again. Here, the same color means the same situation, like the same web page. What does that help?"]),
("s06",["The comparisons are already there. You only have to collect them. For each situation that comes up again, you look at what the agent did there, and how it ended."]),
("s07",["So there are two groups, one inside the other. The large one compares whole attempts. The small one compares single steps in the same situation.","That's why it's called group in group. How does this work in the web shop?"]),
("s08",["In the first attempt, the agent sees a page with search results. It clicks the second item. That's wrong. It goes back, clicks the first item, and buys it. Success!"]),
("s09",["In the second attempt, it sees the same page, but it clicks on next page. It never finds the right item. So that's three choices from one situation. How good was each of them?"]),
("s10",["Here's the first attempt again. The reward comes at the end. For every step before that, it shrinks a little. So a click that leads there sooner gets more. What about the three choices?"]),
("s11",["The first item leads to the reward very soon. The second item needs a detour, so it gets less. And next page gets nothing, because that attempt failed.","Now take the average of the three. The first item is clearly above it. The second one is a little above. And next page is far below. GRPO doesn't see this difference."]),
("s12",["GRPO looks at the whole attempt. So it praises both clicks in the first attempt equally, even the wrong one. Still, the whole attempt says something important."]),
("s13",["The score at the end shows if the path led to the goal. Both scores are added up: one for the attempt, and one for the step. Together, they say how strongly each step is encouraged. The code shows how."]),
("s14",["Here are three parts of the authors' code. First, find the steps with the same situation.","Then, compare them within their small group.","And at the end, add the result to the score of the attempt. Then the method goes into its first tests."]),
("s16",["GiGPO solves clearly more tasks than GRPO, both in the household and in the web shop. And what about other tasks?"]),
("s17",["It also helps with questions that need a web search. The agent learns not to search for the same thing again and again. The authors also checked whether it needs both scores."]),
("s18",["Without the score for single steps, it solves fewer tasks. And without the score for whole attempts, too. So both are needed. This also needs the same moments to come back."]),
("s15",["In a simulated household, most situations come up again.","At the start, there are many very large groups. The agent often runs in circles.","Later, groups of six to eight are the most common. That's about one step from each attempt, so the agent has found a good way. And what does the extra work cost?"]),
("s19",["Most of the time goes into the attempts themselves, and into the learning. To collect and compare the steps takes only a moment. Still, the method has a limit."]),
("s20",["For GiGPO, situations have to come up again. In a very complex world, that may be hard to see. In the worst case, only the score for whole attempts is left. Then it works like GRPO."]),
("s21",["To sum up: many attempts pass through the same situations. Compare what happened there, and every single step gets its own feedback."]),
],{'GiGPO':'Gig P O','GRPO':'G R P O'})
KEEP=set()
PAUSE={'s01_0':1,'s02_0':1.8,'s03_0':1,'s03_1':1.4,'s04_0':1.2,'s05_0':1.6,'s06_0':1.6,'s07_0':.8,'s07_1':1.4,'s08_0':1.6,'s09_0':1.6,'s10_0':1.6,'s11_0':1.4,'s11_1':2,'s12_0':1,'s13_0':2,'s14_0':1.4,'s14_1':1.4,'s14_2':1.6,'s15_0':1,'s15_1':1.4,'s15_2':1.6,'s16_0':1.8,'s17_0':1,'s18_0':1.8,'s19_0':1.4,'s20_0':1.6,'s21_0':1}   # extra seconds after a line
