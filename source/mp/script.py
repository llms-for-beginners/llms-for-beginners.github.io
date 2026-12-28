from say import build
S=build([
("s00",["How do you get many special skills into one single model? Xiaomi's answer from June 2026 is called MOPD. That stands for multi-teacher on-policy distillation."]),
("s01",["Today, models get better by practicing. For math, for following instructions, for programming. Each subject has its own way to practice.","But in the end, you want one model that can do everything. How do you get there?"]),
("s02",["You could practice everything mixed together. But the subjects get in each other's way. When one goes up, another goes down. What else is there?"]),
("s03",["You could practice one after the other. Then the model may forget part of what it learned first.","Or it could copy the answers of specialists. But then it never practices on its own mistakes.","And you could average the weights, the numbers inside the models. That's unreliable. The team has a better way."]),
("s04",["MOPD does it in three stages. First, a common start. All models begin with the same basic training. And then?"]),
("s05",["The second stage is the specialists. From the same start, one model practices only math. One practices only instructions. And one only programming. They can do that at the same time. How do you bring them together?"]),
("s06",["Third, they become teachers for one student. The student also begins at the common start. The teachers don't learn anymore. They're frozen. And each teacher has its own subject."]),
("s07",["That depends on the task. The student gets one, and writes its own answer. If it was a math task, the answer goes to the math teacher.","A programming task goes to the programming teacher. And what does the teacher do with it?"]),
("s08",["The teacher reads the student's text. And for every word, it says: how likely would I have written that here? Why is that better than ordinary practice?"]),
("s11",["In ordinary practice, there's one score for the whole answer. Here, there's feedback on every word. So the student needs fewer examples. And whose texts does it practice on?"]),
("s12",["If it only read other texts, it would never see where its own path goes wrong. With its own texts, it learns in exactly those places. That's what on-policy means. But how does it learn from a comment?"]),
("s09",["Look at the word divide. The teacher finds it more likely than the student does. So the student should write it more often.","With the word two, it's the reverse. So this word should become rarer. And where both agree, nothing changes. But how strong is the push?"]),
("s10",["It depends on how far apart they are. Divide the teacher's value by the student's. A logarithm then turns that into a push.","If the teacher's value is higher, it's a plus. If it's lower, it's a minus. But all these comments take time."]),
("s13",["As soon as an answer is finished, it's sent to the teacher. Meanwhile, the student goes on writing the next one. So how well does all this work?"]),
("s14",["They measure how much of the specialists' progress ends up in the one model. With MOPD, it's almost everything.","Mixed practice comes second. Simply averaging the weights keeps only a third. The subjects don't all suffer in the same way."]),
("s15",["With MOPD, it's almost the same. The student keeps most of the progress in each one. When it copies, or learns one after the other, one subject falls far behind. The next test is with a much larger model."]),
("s18",["Xiaomi used it for its large model, MiMo-V2-Flash. On most tests, the student is even slightly better than its teachers.","On two tests, it's a bit worse. An even stronger teacher should help even more."]),
("s16",["The team tested it. They took a much larger model as the math teacher. Surprisingly, the student got worse at math.","The two are too different. The teacher finds many of the student's words unlikely, so it mostly criticizes. That's why the common start matters. But the student can still get better."]),
("s17",["You can do it all again. The finished student becomes the new start for new specialists. After the second round, it was a little better still. It sounds like a lot of work, but it can be shared."]),
("s19",["Every team works on its own subject. If one training run fails, only that one has to start again. The others just go on."]),
("s20",["To sum up: train a specialist for each subject, from the same start. Then let one student write, while the right teacher comments on every word."]),
],{'MOPD':'M O P D','MiMo-V2-Flash':'Mee mo V two Flash','Xiaomi':'Shao me'})
KEEP=set()
PAUSE={'s01_1':1.2,'s02_0':1.2,'s03_0':1,'s03_1':1,'s03_2':1.4,'s04_0':1,'s05_0':1.6,'s06_0':1.4,'s07_1':1.4,'s08_0':2.5,'s09_0':1.6,'s09_1':1.6,'s10_1':2,'s11_0':1.6,'s12_0':1.6,'s13_0':1.4,'s14_1':2,'s15_0':2,'s18_0':1.8,'s18_1':1.6,'s16_0':1.6,'s16_1':1.4,'s17_0':1.8,'s19_0':1.4,'s20_0':1.2}   # extra seconds after a line
