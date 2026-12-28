One thread: how does the word "it" find the cat? One picture: the sentence, then its three words cat, saw, milk in the same places. yellow = query, purple = key, green = value and share, orange = learned tables, red = hidden or too much.
1. the sentence: "it" means the cat; you look back. A model only has a list of numbers for "it". how can a word look back?
2. library: question, label, content -> query, key, value. how does that work in our sentence?
3. sentence stays on top; "it" asks, keys answer, shares, values, "it" now means the cat. a model only has numbers: where does a query come from?
4. the list of "it" (from 1) goes through three learned tables -> query, key, value as lists. how do you compare two lists?
5. query list stays; keys of cat, saw, milk below; multiply and add = score; softmax = share. is it good that cat takes nearly all?
6. same table; a column slides in: divide. shares get calmer. what are the shares for?
7. same rows; shares times values = new content of "it". every word does it. may every word look at every other word?
8. no: writing; the later words are hidden. sentence stays on top, grid below = mask. how does the paper put it together?
9. the Transformer, Section 3.2.1, Figure 2 (left) and Equation 1. 10. in short. No later papers.
