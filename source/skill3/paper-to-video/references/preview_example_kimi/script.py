from say import build
S=build([
("s00",["How do you build an open AI model that can work on one task for hours?"]),
("s01",["A long job piles up text. For every new word, a model normally looks back at all of it.","And the pile keeps growing, so there's always more to look at."]),
("s02",["So Kimi K3 takes notes as it reads. They stay the same size, however long the text gets.","Most steps only use the notes. One in four still looks back at everything."]),
("s03",["It's also huge, so it doesn't use all of itself at once. It has 896 small experts at every step.","Only 16 wake up for each word. The next word can wake others."]),
("s04",["Then it practices long jobs. It writes code, runs it, and tries again.","Nine specialists practice first, each on its own kind of work. Then they all teach one single model."]),
("s05",["So how long can it keep going? In one run, it designed a small prototype chip by itself, in 48 hours."]),
("s06",["It still trails the two strongest closed models overall.","But it's open: anyone can download it and build on it."]),
],{'K3':'K three','Kimi':'kimmy','AI':'A I'})
