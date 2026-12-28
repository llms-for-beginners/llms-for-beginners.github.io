One thread: a job is too much for one cook, how do several share it? Everyday picture: cooks and pizzas. Main picture: cards with the layers of a model inside. blue = input and text, orange = weights and layers, green = result, red = gradient, yellow = look here / what the cards exchange.
1. one cook, three steps, too many orders. A model has the same problem: one card, a stack of layers, too much text -> how do you split the work?
2. copy: three cooks make whole pizzas -> three cards, whole model each, other text. gradients differ, so they are averaged (all-reduce). the whole model must fit on each card -> what if it doesn't?
3. line up: the same cooks, one step each -> the same cards, one layer each. others wait -> next texts follow. still some waiting -> could all work on the same text at once?
4. cut: two cooks, one pizza, half each -> one layer = list times table; the table is cut, half for each card -> is the result still right?
5. the table with small numbers: each column works alone; cut between columns, the halves move into the two cards -> does the next multiplication need the whole list?
6. same two cards; the next table is cut between rows; the parts are added (all-reduce) -> where is this used?
7. same two cards, now with the names from Megatron-LM, Section 3, Figure 3a. attention: each card takes some heads. 8. in short.
Only the Megatron-LM paper (1909.08053).
