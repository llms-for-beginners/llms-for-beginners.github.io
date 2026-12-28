from say import build
S=build([
("s00",["Where does a model learn to reason? While it reads, or later, when it practices with rewards? This paper tests each training stage on its own."]),
("s01",["A model is trained in stages. First comes pretraining, where it reads a huge amount of text. Then mid-training, which is shorter, with better chosen text. And then RL, which is practice with rewards.","But researchers disagree about RL. Some say it only polishes what a model can already do. Others say it teaches new skills."]),
("s02",["With real models, that's hard to settle. They've read so much of the internet that nobody knows what they had already seen."]),
("s03",["So the authors build a small world of their own. A program writes little math stories. For example: there are 2 elephants. There are 4 more lions than elephants. How many animals are there?","First 2 plus 4, that's 6 lions. Then 2 plus 6, that's 8 animals. So this story needs two steps. The program knows every step."]),
("s04",["They train a small model from zero. During pretraining, it only sees stories with 2 to 10 steps.","So stories with 11 to 14 steps are just beyond what it knows. And 15 to 20 steps are far beyond."]),
("s05",["How can you tell polishing from a new skill? Let the model try the same story 128 times. If at least one try is right, the skill is there. It's just not reliable.","If it fails all 128 times, it really can't do it."]),
("s06",["Now RL practices with stories of the kind the model already knows. The first try gets better. But with 128 tries, nothing changes. So here, RL only polishes."]),
("s07",["For harder stories, it depends on what the model practices with. If the practice is too easy, almost nothing changes. If it's too hard, almost nothing changes either.","But with stories just beyond what it knows, it goes from 44 to 86%. That's a new skill."]),
("s08",["So both sides were right, just in different situations. And there's a practical rule: practice with tasks that fail on the first try, but work at least once in many tries."]),
("s09",["Second question: can RL carry a skill over to a new setting? Say the model knows stories about a zoo. Now it gets stories about a school. The math behind them is the same."]),
("s10",["If pretraining had no school stories at all, RL doesn't help. With 0.1%, it still fails. But 1% is enough. Then RL makes it work, even for stories with 20 steps.","And these few school stories were the easiest kind, with only two steps."]),
("s11",["So RL needs a seed. It can make a small skill grow, but it can't create one from nothing."]),
("s12",["Third question: how should you divide the computing between mid-training and RL? The total stays the same. In one version, 80% goes to mid-training, and 20% to RL. In another, it's the other way round."]),
("s13",["Take stories just beyond what the model knows. Here, a lot of mid-training and a little RL gives the best first try. For stories far beyond, it's better to do a little mid-training, and a lot of RL."]),
("s14",["And RL alone isn't the best choice. On the hardest stories, mid-training plus RL is about 11 points better, with the same computing."]),
("s15",["The last question is what to reward. Usually, only the final answer counts. But a model can get the right answer in a wrong way. For example, with two mistakes that cancel out.","Then it gets rewarded for bad reasoning."]),
("s16",["So the authors also check every step. The answer counts 20%, and the steps count 80%.","Say the answer is right, but only half of the steps are. Then the reward is 0.2, plus 0.8 times one half. That's 0.6. For a full point, everything has to be right."]),
("s17",["This helps. On the hard stories, the first try gets 4 to 5% better. And the model makes fewer mistakes in its reasoning."]),
("s18",["There are limits. The model is very small, with 100 million weights. And it only solves made-up math stories. Real models and real texts are much messier."]),
("s19",["To sum up: pretraining plants the seeds. Mid-training prepares the ground. And RL makes the skills grow, if the practice has the right difficulty.","And it helps to check the steps, not only the answer."]),
],{'RL':'R L'})
KEEP=set()
