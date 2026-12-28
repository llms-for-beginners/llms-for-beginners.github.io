from say import build
S=build([
("s00",["A memory of fixed size fills up. So a model has to forget, and it has to correct. How can it do both?"]),
("s01",["Think of the price board in a small shop: apples, bread, milk. The board never gets bigger. When a price changes, you write the new one next to the old one.","Soon the board is full, and nobody knows which price counts. A model with a memory of fixed size has the same problem. What does its memory look like?"]),
("s02",["It stores pairs of a key and a value. A key says what it's about, like apples. A value is the content, like the price. Every word that comes in adds a pair.","But if the model only adds, old and new get mixed up. So something has to go. There are two ways to do that."]),
("s03",["The first way is a gate. That's a number between zero and one. Before anything new comes in, the whole memory is multiplied by it.","Near one, almost everything stays. Near zero, almost everything is wiped. The model chooses the gate again for each word.","But the gate treats every line the same. What if only one price is wrong?"]),
("s04",["Say apples now cost four instead of ten. If you just add the new price, the memory says fourteen. That's wrong.","The delta rule looks first: what's stored for apples? It takes this old price out, and writes the new one. Bread and milk stay as they are.","Delta means difference: only the difference gets written. But what if every price changes?"]),
("s05",["Then the whole board is old. The delta rule corrects only one line at a time. So it can't clear the board quickly.","The gate can clear everything at once. But it can't pick out a single line. Each one can do what the other can't. So it makes sense to use both."]),
("s06",["That's the gated delta rule. First the gate fades the whole memory. Then the delta rule corrects one line.","With the gate near one, only that line changes. With the gate near zero, the board is cleared, and only the new pair is left. The paper writes this in one formula."]),
("s07",["As one step for every word. The old memory comes in, and the gate fades it.","Then the old value for this key is taken out, and the new value is put in. That's the new memory. A second number, beta, says how strongly to write.","Mamba 2 has only the gate: it fades and adds. In most of the paper's tests, the network with both did better."]),
("s08",["To sum up: a gate can clear a lot at once. The delta rule corrects one thing at a time. Together, they keep a memory of fixed size up to date."]),
],{'Mamba 2':'Mamba two'})
KEEP=set()
PAUSE={'s01_0':1,'s01_1':1,'s02_0':1.2,'s02_1':1,'s03_0':1,'s03_1':1.4,'s03_2':.6,'s04_0':1.2,'s04_1':1.5,'s04_2':.8,'s05_0':1,'s05_1':1.5,'s06_0':1.2,'s06_1':1.6,'s07_0':1,'s07_1':2,'s07_2':1.8,'s08_0':1}   # extra seconds after a line
