Fix and partly new. One thread: an AI that explains a search well but gets lost doing it, so it writes a tiny model that does it. One main picture: a maze (Figure 5 small, Figure 14 larger). No states of our own runs.
orange = written weights and path, blue = attention and start, green = update and goal, purple = language model, yellow = look here.
1. s01 AI explains the maze, then gets lost in it. Is there another way?
2. s02 same maze; the AI writes one step, the step repeats (Figure 5 strip). Can it solve them, and could training find it? (s03)
3. s04 one cell becomes a list of notes, attention, MLP, loop. What about small errors?
4. s06 exact lookup, s07 snapping (Figure 2). Who writes the weights? s08 build protocol (Figure 3). What did it write for the maze?
5. s09 notes of one cell (Figure 4), s10 the wave on the same small maze, remainder of three; s11 the sum for one cell; s12 arrows and path; s13 same on a larger maze (Figure 14). Does it hold in a test?
6. s14 result, smaller still. Can training find it? s15 ladder (Figure 6), s16 narrow peak (Figures 7, 8). Only for this size?
7. s17 larger mazes. Why not simply in text? s19 Table 2. Only mazes?
8. s20 three other puzzles. Can others read the weights? s21 read, s22 edit (Figure 14). Where does it stop? s24 limits, s25 in short.
