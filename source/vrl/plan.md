Source: the article "A Primer on RL-Post-Training for LLMs". Picture from start to end: a cook, a guest, and the loop try, score, learn. Three questions: who gives the score, better than what, how often to reuse (tag at the top right).
s01 cook and guest -> what does feedback look like for a model?
s02 the same loop with a model, and three questions -> how does a score change the model?
s03 score minus expected -> who gives the score?
s04 people rank, a reward model learns to score -> how does it learn that?
s05 the better answer has to score higher -> how does it train the language model?
s06 PPO, four models -> can an answer be used more than once?
s07 the ratio and its limit -> what can still go wrong?
s08 much work, reward hacking -> is there a simpler way?
s09 DPO learns from the pairs -> how is the comparison done?
s10 the gap -> what's missing?
s12 fixed pairs; a program as the judge -> better than what?
s13 GRPO, the group -> how strong is the push?
s14 distance divided by spread -> what if all answers are the same?
s16 groups that teach nothing -> does the model still try different ways?
s17 entropy -> why does it stop trying?
s18 rare words and the limit -> does every word count the same?
s19 length -> GRPO also divides by the spread, is that fair?
s20 lopsided groups -> what if a task takes many steps?
s21 an agent -> what if one run takes very long?
s22 pause, old words left out -> who earned the score?
s23 three ways to give credit -> does a large model use these ideas?
s24 Kimi K3, three stages -> how does a specialist learn?
s25 the known parts together -> how do nine become one?
s26 a teacher for every word -> how do the methods compare?
s27 side by side -> what stays the same?
s28 the loop, and the cook again.
Left out: both code slides (they repeated the math), the calculations read aloud.
