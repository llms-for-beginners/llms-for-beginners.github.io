from say import build
S=build([
("s00",["What if one AI could write another AI by hand?"]),
("s01",["AI chatbots can explain how to search a maze. But when they search one themselves, they often get lost.","One wrong step ruins the whole answer."]),
("s02",["So the authors asked an AI for something else. Don't solve the maze. Write a tiny model that solves it.","Every number inside is written directly, without any training."]),
("s03",["The AI writes just one small step: look at your neighbors, then update yourself.","The tiny model repeats that step, again and again."]),
("s04",["So a wave spreads out from the goal. Once it reaches the start, the path grows back to the goal.","It solved every maze in the test."]),
("s05",["And a bigger maze only takes more rounds. The same step even solved one with ten billion cells."]),
("s06",["Could normal training find this model too? Starting from scratch, it never solved a single test maze.","The solution is there, but it's a very small target."]),
("s07",["It only works when the steps are already known. Still, an AI that gets lost in a maze can build something that doesn't."]),
],{})
