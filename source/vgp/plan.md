Thread: how does a model with 175 billion weights fit on one graphics card? Main picture: weights that move to marks on a ruler, then the paper's table of weights.
1. 16 bits: far too big, 4 bits: just too big, 3 bits: fits. What happens to a number with so few bits?
2. rounding to the nearest mark. Do the small mistakes add up?
3. a score for the model; simple rounding breaks at 3 bits. Is there a better way?
4. ask if the layer's answer stays the same. How, when the weights change?
5. three weights: the others make up for each mistake. And in a real layer?
6. column by column, with a side table. Quick enough for billions?
7. same order, blocks, steadier calculation (one picture after the other). 8. the code. How long does it take?
9. a few hours. Is it still as good? 10. 4 bits: close. But 3 bits are needed.
11. 3 bits: the largest model holds up, some smaller ones lose more. Does it fit now?
12. one card, three times faster. What doesn't get better? 13. limits. 14. in short.
