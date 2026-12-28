import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source')
from say import build
S=build([
("s00",["MegaScale is the system ByteDance built to train language models on more than 10,000 graphics cards. How do you keep so many cards working together?"]),
("s01",["Think of a huge rowing boat. Everyone has to pull together. If one rower is slow, the whole boat is slow. If one falls ill, someone else has to step in.",
 "Training a large model is like that. Thousands of cards work on one job. So there are two problems: keep every card busy, and keep the job running. Normally, the cards are less busy than you'd think."]),
("s02",["To measure that, compare the useful work a card does with the most it could ever do. With an earlier open system, the cards reached less than half.",
 "MegaScale got clearly more than half. How did it get there?"]),
("s04",["It starts with the model itself. Two changes make it faster. A model is a stack of layers, and each layer has two blocks. Normally, the second block waits for the first. Here, both run side by side.",
 "The other change: each word looks back only at the words close to it. That's less work. In a test with a smaller model, it still learned about as well. But the cards also have to talk. And that can take long."]),
("s03",["A lot of time is lost to messages. The cards share one model, so they keep sending results to each other. Before, a card calculated, then stopped to send, then calculated again.",
 "MegaScale sends the messages while the card calculates the next part. So much of the waiting is hidden. But before any of this, a job has to start. With so many cards, that takes a while."]),
("s06",["At first, all cards have to find each other and connect. With two thousand cards, that took over a quarter of an hour. They all used one shared list, and it served them one by one.",
 "MegaScale uses a faster list. The cards also stop to wait for each other far less often. Now it takes only seconds. The job is running. But what if something breaks?"]),
("s07",["Every machine keeps sending a small sign of life, like a heartbeat. If one goes quiet, the training pauses, and all machines test themselves.",
 "The broken one is taken out, and a healthy one steps in. Then the training goes on from the last save. But saving costs time, too."]),
("s08",["Saving happens in two steps. First, each card copies its work into the memory of its machine. That's quick, and the card goes back to training.",
 "Then a helper writes the copy to the slow storage, in the background. But what if a machine isn't broken, only slow?"]),
("s09",["That's harder to see. A few machines took longer for the same work. And as in the boat, everyone waits for the slowest.",
 "So the authors timed every machine, and turned the times into a color map. The slow ones stand out, and can be taken out. Then the authors measure what all this brings."]),
("s11",["In the largest test, MegaScale was about a third faster than the earlier system. With fewer cards, the lead was smaller, but MegaScale was always ahead. Which change helped the most?"]),
("s05",["The authors added one change after the other. First came the faster model. Then the hidden messages, and that was the largest gain.",
 "Then came faster basic operations, and larger batches. A batch is the text the cards learn from in one step. And then it has to last for weeks."]),
("s12",["The authors show one real run: more than 10,000 cards, for several weeks. The training had to restart over a hundred times. And still, the model kept getting better.",
 "Most problems were found and fixed automatically. And after a crash, it took only minutes to catch up. There was another surprise, too."]),
("s10",["In long runs, the training got slower and slower. But the calculations took as long as ever. So what was it?",
 "It was the code. For example, small clean-up jobs ran at irregular moments. They pushed the cards out of step, more and more. After the fix, the speed stayed steady. So what does the paper leave open?"]),
("s13",["The model from the long run is private. The paper doesn't say how good it is.",
 "And the results come from one kind of card. Clusters with newer cards were still being built."]),
("s14",["To sum up: send while you calculate, watch every machine, and step in quickly when one breaks. That's how thousands of cards can pull together for weeks."]),
])
KEEP=set()
PAUSE={'s01_0':1.5,'s01_1':1.5,'s02_0':1.2,'s02_1':1.5,'s03_0':1.2,'s03_1':1.5,'s04_0':1.8,'s04_1':3,'s05_0':1.2,'s05_1':1.5,'s06_0':1.2,'s06_1':1.5,'s07_0':1.2,'s07_1':1.5,'s08_0':1.2,'s08_1':1.5,'s09_0':1.5,'s09_1':1.5,'s10_0':1.2,'s10_1':1.5,'s11_0':3,'s12_0':1.5,'s12_1':1.8,'s13_0':1,'s13_1':1.5,'s14_0':1.5}
