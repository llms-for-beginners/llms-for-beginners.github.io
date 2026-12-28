One thread: is a second look worth it in a very large model? One everyday picture: an office building. A document goes up floor by floor; people on each floor improve it.
floors = layers, people = weights, front desk = router and attention, specialists = experts.
orange = shared weights, purple = a separate copy, gray = the normal model (as in the paper's Figure 2), blue = the document, green = good, red = mistakes.
s01 the building: build more floors, or go through the same floors again. Does looping still pay off in a very large model?
s02 floors become layers; almost half of them run twice. In which order?
s04 the same layers in two orders; the whole block again works better. Must both passes use exactly the same weights?
s05 inside one floor: front desk and specialists -> router and experts; second pass gets its own desk, same experts. What does it cost?
s06 model size as bars: full copy against shared experts. Does the small version keep up?
s07 software tasks solved: it does. Why is it so good?
s08 a student who learns by heart -> the normal model's two error curves (Table E.1). Does the loop do better?
s09 loop against normal model on known and new examples; gain grows with repetition. Extra work or sharing?
s11 harder training of a smaller model, curves from Table E.2: the copy gets worse, the loop doesn't. Why would sharing help?
s12 the twins drift apart; in the loop there is one set. What does it bring in real work?
s13 three work tests. Does it need longer for that?
s14 fewer written pages; thinking in layers. Is it free?
s15 no: more work per word; and the best sharing depends on the start.
s16 in short, on the building.
Left out: attention layout, losses by source, appendix results.
