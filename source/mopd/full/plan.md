1. Question: can three single-skill experts be combined into one model?
2. Problem: training all skills together makes them compete; separate experts are hard to recombine.
3. Ideas: student writes, teacher scores every token; each answer goes to its own subject's teacher; all start from the same model.
4. Did: student within 0.8-1.5 points of each expert; mean 86.7.
5. Limit: copies the teacher's tricks (only the letter e); extra compute; short answers pull less.
6. Left out: importance sampling ratio, top-k variant, dynamic sampling, clipping of the GRPO ratio, dataset names, config examples.
Order follows the article; the two worked examples and code from "How we built it" are moved next to the idea they explain.
