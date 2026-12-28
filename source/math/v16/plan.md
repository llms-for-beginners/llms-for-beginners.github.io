One thread: count before you start. One picture: a kitchen (recipe, work, table), which turns into a row of four layers above a memory.
s01 kitchen: recipe, work, table -> parameters, FLOPs, memory (names slide in under the same pictures). How do you count the first one?
s02 one layer as a grid (inputs on top, outputs at the side) -> grid grows twice as wide both ways: four times the weights -> grid shrinks into layer 1 of a row. What does the model do with each weight?
s03 one weight: multiply, add = 2 FLOPs -> the same grid, 2 in every cell, for every word. Is that all in training?
s04 row of four layers stays: forward, then back at twice the work. Does training need more memory, too?
s05 kitchen: steps on top, a bowl kept from each on the table -> steps become layers, bowls become results, table becomes memory -> it fills up. What can you do?
s06 kitchen: pour bowls away, cook again -> the same with results -> free memory, one more pass forward. Is that worth it?
s07 the paper: its own count (4 parts, Appendix) stays on top, below it its measurement (Figure 17, Section 5.6).
s08 in short. Only 2104.04473.
