One thread: how can a model keep notes instead of reading every old word again? One example: the words cat, saw, milk with one number each. Colors: yellow = query, purple = key, green = value, orange = notes and memory, blue = result, red = normal order / in the way.
1. party: ask everyone, or keep one page of notes (orange notebook). what would a model write down?
2. sentence: "it" has a query; earlier words have key and value; "drank" makes all labels be read again. how much work is that?
3. the three words, one number each, around an empty table. the table fills row by row; values below, the mix at the right. the table grows too fast. can we avoid it?
4. same numbers, other order (the pill "query" moves to the end): key x value = note, all notes = one memory; the query comes last; same mixes. why doesn't normal attention do that?
5. the order strip stays on top; softmax slides into its middle. it has two jobs. who does them now?
6. the strip stays; job 1 goes to the front (feature map), job 2 to the end (divide). middle is empty. what changes when a model writes?
7. the memory (same 15, 15, 17) goes along the row of words and is updated = recurrence, RNN. how much work does that save?
8. tiles per new word: rising against flat. a price? weights differ from softmax; speech test. how does the paper put it together?
9. Section 3.4, equations 18-20: one step with memory s and total z. 10. in short. No other papers, no blur.
