from say import build
S=build([
("s00",["How do you build an open AI model that can work on one task for hours?"]),
("s01",["A long job piles up text. For every new word, a model normally looks back at all of it.","And the pile keeps growing. How can a model keep up?"]),
("s02",["Kimi K3 takes notes as it reads. They stay the same size, however long the text gets.","It works in many steps. Most only use the notes. One in four still looks back at everything. But the model is huge, too."]),
("s03",["So it doesn't use all of itself at once. Almost every step has 896 small parts, called experts.","Only 16 wake up for a word. The next word can wake others. But how does it learn long jobs?"]),
("s04",["It practices them: it writes code, runs it, and tries again.","Nine specialists practice first: three kinds of work, with a little, more, or a lot of thinking. Then they all teach one model. And then it works alone, for a long time."]),
("s05",["In one run, it worked for 48 hours, and designed a small prototype chip by itself.","It's an early proof of concept, tested in a simulation. Compared with other models, the picture is mixed."]),
("s06",["It still trails the two strongest closed models. But this one is open, so others can build on it."]),
("s07",["To sum up: it takes notes, wakes only a few experts, and learns from nine specialists."]),
],{'K3':'K three','Kimi':'kimmy','AI':'A I'})
PAUSE={'s01_0': 0.4, 's01_1': 1, 's02_0': 0.6, 's02_1': 1, 's03_0': 0.5, 's03_1': 0.9, 's04_0': 0.9, 's04_1': 1, 's05_0': 0.5, 's05_1': 1, 's06_0': 1, 's07_0': 1.5}   # extra seconds after a line
