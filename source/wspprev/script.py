from say import build
S=build([
("s00",["What if one AI could write another AI by hand?"]),
("s01",["AI chatbots can explain how to search a maze. But when they search one themselves, they often get lost.","One wrong step ruins the whole answer."]),
("s02",["So the authors asked an AI for something else. Don't solve the maze. Write a tiny model that solves it.",
 "Every number inside is written directly, without any training. But how can something so small solve a whole maze?"]),
("s03",["It only needs one small step: look at your neighbors, then update yourself.","The tiny model repeats that step, again and again."]),
("s04",["So a wave spreads out from the goal. Once it reaches the start, the path grows back to the goal.","It solved every maze in the test. But what about bigger ones?"]),
("s05",["A bigger maze only takes more rounds. The same step even solved one with ten billion cells.","You'd think that normal training finds this model, too."]),
("s06",["Starting from scratch, training never solved a single test maze.","The solution is there, but it's a very small target. But writing by hand isn't always better."]),
("s07",["It only works when the steps are already known. So it doesn't fit open tasks, such as writing a story.","Still, an AI that gets lost in a maze can build something that doesn't."]),
],{})
PAUSE={'s01_0':.6,'s02_0':.6,'s02_1':.8,'s03_0':.6,'s03_1':.6,'s04_0':1,'s05_0':.6,'s05_1':.8,'s06_0':.6,'s06_1':.8,'s07_0':.4,'s07_1':2.2}   # extra seconds after a line
