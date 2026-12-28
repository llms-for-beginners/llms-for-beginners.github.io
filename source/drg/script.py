from say import build
S=build([
("s00",["When a model learns to think by practicing, how much of that is real progress? This paper takes a critical look."]),
("s01",["DeepSeek showed it with R1-Zero: a raw model practices hard questions, and starts to think. Its answers get longer and longer. Many took that as a sign of better thinking. This paper isn't so sure."]),
("s02",["The authors check two things. First, the model at the start: what can it already do? And second, the practice itself: does the method do what it should?","They begin with the raw model."]),
("s03",["It has only learned to continue text. If you ask it something, it may simply write on. So you put the question into a template, a fixed form. Then it answers.","But not every raw model needs that."]),
("s04",["There's a popular family of raw models, Qwen 2.5, that works best without any template. That's a surprise. The authors suspect that these models already saw many questions with answers in their first training.","So a raw model may bring more than you'd think. And the raw model can do something else."]),
("s05",["There's a famous aha moment, when a model stops and rethinks. The authors look for it before the practice, and it's already there. Even in DeepSeek's own raw model.","And after the practice, checking itself more often didn't mean more right answers. So what does the practice really do?"]),
("s06",["It uses a method called GRPO. The model answers each question several times. From each score, you subtract the group average. That tells you which answers were better than expected.","So far, so good. But GRPO does something more."]),
("s07",["It divides two more times. Once by the length of the answer. And once by the spread of the scores, so how far apart they are. But both cause a problem.","The first one is the length."]),
("s08",["The penalty for a wrong answer is shared among all its words. In a short answer, each word gets a clear piece. In a long one, each word gets only a tiny piece.","And what does the model learn from that?"]),
("s09",["A long wrong answer is hardly punished. So when the model doesn't know the answer, it pays to write a lot. For right answers, it's the other way around. There, short ones are favored.","That's the first problem. The second problem is the spread."]),
("s10",["In this group, half of the answers are right. The scores are far apart, so the spread is large. Dividing by it makes the signal stronger.","Here, only one answer is right. Now the spread is smaller, so the signal gets even stronger. Which questions does that favor?"]),
("s11",["Look at the very hard ones, and the very easy ones. They count more than those in the middle. That's only a side effect of the math.","And GRPO isn't alone with such problems."]),
("s16",["The authors searched for the problem with the length in other places, too. Five popular open programs for an older method, PPO, had it as well.","So how do you fix it?"]),
("s12",["You leave out both divisions. The new method is called Dr. GRPO. That stands for GRPO done right.","This changes how the model answers."]),
("s14",["Look at the length. With GRPO, the answers keep growing, even when the scores hardly improve anymore. With Dr. GRPO, they don't grow so wildly.","Which answers get shorter?"]),
("s15",["Wrong answers in particular get shorter, and the accuracy stays about the same. So a part of the long thinking was probably not insight, but a side effect.","Now the method is repaired. But what should the model practice on?"]),
("s17",["If the template fits the model, even simple school questions are enough. They nearly double the score on much harder ones.","It seems that practice brings out what's already there. And if there isn't much?"]),
("s18",["Then practice alone helps only a little. But if the model reads a lot of math first, the practice brings much more.","So it takes a good raw model, and a method without side effects. How far can you get with that?"]),
("s19",["The authors train their own model with this recipe. On a hard math competition, a fairly small model does better than the others of its size. And the training took little more than a day.","What does all this say about models that learn to think?"]),
("s20",["Be careful with big claims. Some of the skill was already in the raw model. And some of the extra length probably came from the method, not from better thinking."]),
("s21",["To sum up: look closely at what the raw model can already do. And don't divide by the length, or by the spread. Sometimes, less is more."]),
],{'Dr. GRPO':'Doctor G R P O','GRPO':'G R P O','PPO':'P P O','R1-Zero':'R one Zero','Qwen 2.5':'Kwen two point five'})
KEEP=set()
PAUSE={'s01_0':1.4,'s02_0':1,'s02_1':1.2,'s03_0':2.2,'s03_1':.8,'s04_0':1.6,'s04_1':.6,'s05_0':1.2,'s05_1':1,'s06_0':1.6,'s07_0':1.6,'s07_1':1.1,'s08_0':1.6,'s09_0':1.6,'s09_1':.5,'s10_0':1,'s10_1':1.4,'s11_0':1.4,'s16_0':1.4,'s12_0':1.4,'s14_0':1.6,'s15_0':1.4,'s17_0':1.2,'s17_1':1,'s18_0':1.4,'s19_0':1.6,'s20_0':1.6,'s21_0':1.2}   # extra seconds after a line
