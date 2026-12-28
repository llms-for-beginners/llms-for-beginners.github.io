from say import build
S=build([
("s00",["You have a fixed amount of computing for training a model. How much should go into reading, and how much into practice? This paper studies the question with chess."]),
("s01",["Training has two big parts. First comes pretraining, where the model reads a lot. Later comes RL, where it practices and gets rewards.","The two are mostly studied apart. So it's not clear how one changes what you get from the other."]),
("s02",["Why chess? The rules are fixed, and a program can check every answer. And small models are enough. So the authors can train many of them from zero, from 5 million up to one billion weights."]),
("s03",["The training copies how language models are made. Step one: the model reads games that people played online.","Each move is written as a few tokens: the piece, where it stands, and where it goes. In total, that's 54 billion tokens."]),
("s04",["Step two: it studies written thoughts. A model tries several ways to continue a game. They're joined into a tree, and the tree is written out as one long text. So the new model learns to think before it moves."]),
("s05",["Step three is practice, with chess puzzles. The model plays a move, the program answers, and so on. If every move is right, the reward is 1. With one wrong move, it's 0."]),
("s06",["Now the first finding. Pretraining sets the level. You can measure how well a model predicts the next move after reading. That number alone says a lot about its puzzle score after practice."]),
("s07",["The second finding is about speed. A model that has read more also gains more from the same amount of practice. So reading helps twice: with a better start, and with faster progress."]),
("s08",["The paper puts both into one formula: the score is a start, plus a step for every ten times more practice.","Say the start is 40 points, and the step is 5. Then a hundred times more practice gives 50. If the model has read more, the step might be 10. Then it's 60."]),
("s09",["So what's the best split? For a model with 50 million weights, about 20% of the computing should go into practice. For 680 million, it's about 28%.","So the more computing you have, the bigger the share for practice."]),
("s10",["But the order matters. If the model has read too little, practice brings only small gains. So at first, it's better to spend almost everything on reading."]),
("s11",["Next question: what does practice really change? On easy puzzles, the model often had the right move among its favorites already. Practice makes that move much more likely."]),
("s12",["On hard puzzles, something else happens more often. The right move was almost never chosen before, less than 5% of the time. After practice, it's among the top three. The authors call this tail discovery."]),
("s13",["In the code, it's a simple check. Is the right move in the top three now, but not before? And was its chance below 5%? Then it's tail discovery.","There's a bad case too. Sometimes practice makes a wrong favorite even stronger. That also gets more common on hard puzzles."]),
("s14",["The written thoughts change as well. After practice, the model looks at more different moves. But it doesn't look further ahead. Lines of more than five moves are still hard."]),
("s15",["Does this also hold outside chess? The authors train a language model with one billion weights on math texts, and save it at 14 points.","The pattern is the same: more reading gives a better score after practice, and faster progress."]),
("s16",["There are limits. Chess is a narrow world, where every answer can be checked. The models are small, with at most one billion weights. And for math, it's just one case study."]),
("s17",["To sum up: reading sets the level, and it also sets how fast practice helps.","With more computing, practice should get a bigger share. And on hard problems, it can bring out moves that the model almost never tried."]),
],{'RL':'R L'})
KEEP=set()
