from say import build
S=build([
("s00",["How can an agent learn, without expensive computers waiting around? This paper from Tsinghua University, from July 2026, suggests SAO."]),
("s01",["An agent is a language model that uses tools, step by step. It practices by trying out tasks. One task may be done in a minute. Another may take an hour. Why is that a problem?"]),
("s02",["In ordinary training, everyone waits for the slowest. The learning only begins when all attempts are finished. Until then, many graphics cards stand idle. But they don't have to wait."]),
("s03",["The model can learn while other attempts are still running. Whenever one is done, it goes straight into the training. That's called asynchronous. But this has a catch."]),
("s04",["While an attempt is running, the model keeps learning. So when the attempt is finished, it was made by an older version. The longer it took, the more out of date it is. What makes this even worse?"]),
("s05",["A known method, GRPO, needs several attempts at the same task, to compare them. So the fast ones have to wait for the slow ones. And while they wait, they get old. So the authors do it without the group."]),
("s06",["SAO uses just one attempt per task. As soon as it's done, the model learns from it. But now, there's nothing to compare with. So how do you know if an attempt was good?"]),
("s07",["Say this attempt gets one point. Is that good? It depends on what you expected. So there's a second model. It guesses how many points to expect. That's called the value model. And the guess matters."]),
("s08",["On an easy task, it expects a lot. The agent gets the point, so that's only a little better than expected.","On a hard task, it expects very little. So the same point is a big success, and the model learns much more from it. But there's still the old problem: attempts can be out of date."]),
("s14",["So SAO checks every single word. How likely was it when it was written? And how likely is it now, for the newer model?","If the two are too far apart, the word is ignored. So there has to be a limit."]),
("s15",["There's an allowed range. A word that is about as likely as before still counts. One that has become much less likely is dropped. And so is one that has become much more likely.","An older method, PPO, only cuts some of these words. SAO drops everything outside the range. That takes care of old words. But what if the value model guesses wrong?"]),
("s09",["Then the main model learns the wrong thing, and the training gets unstable. So the authors take care of the value model in four ways. Each one makes the guess better."]),
("s10",["First, the value model learns more often. For each step of the main model, it takes two. That way, it keeps up. But it also has to stay calm."]),
("s11",["So, second, a part of it is frozen. The model is built from two kinds of layers. The attention layers, which connect the words, caused most of the unrest.","So they stay as they are. Only the other kind, the expert layers, goes on learning. What else can disturb the guess?"]),
("s12",["An agent acts, and then a program replies. That reply isn't its own work. So, third, the calculation jumps from one action straight to the next. And how does it all begin?"]),
("s13",["Fourth, the value model is trained on a lot of data before the practice starts. So its guesses are useful from the beginning. Together, these changes should keep the training stable."]),
("s16",["In the authors' test, ordinary GRPO soon collapsed. With the rule for old words, GRPO stays stable. SAO uses the rule, too, and it's ahead most of the time. What does that bring in the end?"]),
("s17",["In a math competition, SAO gets almost everything right. And it fixes more real software bugs than GRPO. But it needs a second model. So it has to be worth it."]),
("s20",["The authors test that. Without it, the score falls a lot. And with less care, it's a bit lower, too.","But it has a price: a second model needs memory and training. SAO was also used to train a very large open model, GLM-5.2. Sometimes, the goal itself changes."]),
("s18",["They tested that with writing. The reader's taste changes twice: from cute to dramatic, and then to classical. Each time, the score drops first.","SAO recovers quickly. The gray line only uses an average of past scores, and it takes longer. GRPO can't work here at all, because each task gets only one answer. So what's worth remembering?"]),
("s21",["To sum up: learn from each attempt right away. Let a well-trained second model say what to expect. And ignore words that are out of date."]),
],{'SAO':'S A O','GRPO':'G R P O','PPO':'P P O','GLM-5.2':'G L M five point two','Tsinghua':'Ching hwa'})
KEEP=set()
PAUSE={'s01_0':1,'s02_0':1.4,'s03_0':1,'s04_0':1.4,'s05_0':1.6,'s06_0':1.2,'s07_0':1.4,'s08_0':1.4,'s08_1':1.6,'s09_0':1.9,'s10_0':2,'s11_0':1,'s11_1':1.4,'s12_0':1.6,'s13_0':1,'s14_0':1.6,'s14_1':1.6,'s15_0':1.6,'s15_1':1.4,'s16_0':2,'s17_0':2,'s18_0':1.4,'s18_1':1.6,'s20_0':1,'s20_1':1.4,'s21_0':1.2}   # extra seconds after a line
