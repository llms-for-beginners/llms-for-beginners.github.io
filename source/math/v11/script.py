from say import build
S=build([
("s00",["One look at a sentence is often not enough. So a Transformer looks several times at once, with many heads."]),
("s01",["Three people read the same sentence: the cat saw the milk, so it drank. The first one asks: who drank? The second one asks: what did it drink? And the third one just checks the word before.","Together, they find more than one reader alone. What is such a reader in a model?"]),
("s02",["It's called attention, and it lets a word look at other words, and collect what it needs. The word “drank” asks who drank. So it looks at the cat.","But it also needs the milk. With only one attention, both go into the same mix. Then it's hard to tell who drank, and what. So why not look several times?"]),
("s03",["That's the idea of many heads. A head is one attention, with its own question. Head one finds the cat. Head two finds the milk. And head three looks at the word before.","Now the answers stay apart, because each head keeps its own result. Three heads sound like three times the work."]),
("s04",["For a model, a word is a long list of numbers. Each head multiplies it by its own table, and gets a shorter list.","So several small heads need about as much work as one large one. But who tells each head what to look for?"]),
("s05",["The heads have to find out by themselves. These are the words that each head looks at, when it reads for “drank”. At the start, the tables are random, so the heads look anywhere.","Training changes every table a little at a time. So each head can learn to look for something different. But now the word has three results. And they have to become one."]),
("s06",["First, the short lists are put side by side. That makes one long list again. But its parts still stand apart.","So one more learned table mixes them. Now the list for “drank” holds both: who drank, and what. How many heads does the Transformer have?"]),
("s07",["It has eight, and they all work the same way. Every word brings a question, a label, and its content. The paper calls them query, key and value.","Each head makes them shorter, with its own tables. Then it does its attention. All eight heads work at the same time.","At the end, the eight results are joined, and one last table mixes them. The paper calls this multi-head attention."]),
("s08",["To sum up: one attention gives only one mix. Many heads can look for different things at the same time. Each one works with a shorter list. At the end, their results are joined and mixed."]),
],{})
KEEP=set()
PAUSE={'s01_0':1.5,'s01_1':1,'s02_0':1.2,'s02_1':1.6,'s03_0':1.6,'s03_1':1.5,'s04_0':1.5,'s04_1':1.5,'s05_0':1.2,'s05_1':1.5,'s06_0':1.2,'s06_1':1.8,'s07_0':1.4,'s07_1':1.6,'s07_2':2.4,'s08_0':1.2}   # extra seconds after a line
