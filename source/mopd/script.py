from say import build
S=build([
("s00",["Can three AI experts be packed into one model?"]),
("s01",["Say one AI should learn three things: math, following instructions, and number puzzles.","Taught all at once, they can pull against each other. There's another way."]),
("s02",["This recipe starts with three copies of the same model. Each copy practices just one subject, until it's an expert. But now there are three models."]),
("s03",["So one student has to learn from all three. The simple way is to study answers the experts wrote.","But that doesn't teach it to recover from its own mistakes. What would?"]),
("s04",["Here, the student writes the answers itself. And an expert marks them, word by word.","It's like homework in three subjects, where each one goes to the right teacher. And it has already been tried on a large model."]),
("s05",["The method comes from a team at Xiaomi. When Together AI tried it, one student came close to all three experts.","But it had learned something else from them, too."]),
("s06",["It copied a bad habit. Asked for a database query with many e's in it, one expert wrote only the letter e.","And the student did the same. What can you do about that?"]),
("s07",["Read what the experts write first, because the student copies that too.","To sum up: one student writes, the right expert marks every word, and three experts become one."]),
],{'Xiaomi':'Shao me',"e's":'ees','letter e':'letter E'})
PAUSE={'s01_0': 0.4, 's01_1': 1, 's02_0': 1, 's03_0': 1, 's03_1': 1, 's04_0': 1.4, 's04_1': 1, 's05_0': 1.2, 's05_1': 1.4, 's06_0': 1.2, 's06_1': 1, 's07_0': 0.8, 's07_1': 1.5}   # extra seconds after a line
