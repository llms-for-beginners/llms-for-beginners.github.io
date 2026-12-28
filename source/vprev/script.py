import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source')
from say import build
S=build([
("s00",["How do language models learn from feedback? Here's how it changed, from 2022 to 2026."]),
("s01",["It's always the same loop. The model tries. Something scores the answer. And the model learns from it.","What changed over the years is who gives the score, and how the model learns from it."]),
("s02",["In 2022, people ranked the answers. A second model learned what they prefer, and then scored new answers. This is called RLHF.","Soon, someone tried it without the second model."]),
("s03",["In 2023, DPO made it simpler. The model learns directly from pairs: a better answer, and a worse one. No scoring model needed.","But the pairs are fixed. Who can judge new answers?"]),
("s04",["In 2024, programs became the judge. For math and code, they can check if an answer is right.","And with GRPO, the model answers the same question several times. It learns from the answers that did better than the rest.","But that doesn't always go well."]),
("s05",["In 2025, researchers saw two problems. Models had stopped trying new things, and wrong answers grew longer and longer.","So they changed the rules. Rare words keep counting, and a long wrong answer no longer gets off lightly.","But what if a job takes many steps?"]),
("s06",["Then came agents, and now the model uses tools, step by step. It runs tests, reads files, and fixes code. And one score at the end has to teach it all of those steps. How can one model get good at so many different jobs?"]),
("s07",["In 2026, Kimi K3 brought many of these ideas together. Nine specialists were trained first. Then they became the teachers of one single model.","So what has changed over the years?"]),
("s08",["From people, to programs, to teachers. The full video walks through each step, following the article by Gaurav."]),
])
PAUSE={'s01_0': 0.5, 's01_1': 0.8, 's02_0': 0.3, 's02_1': 0.7, 's03_0': 0.4, 's03_1': 0.8, 's04_0': 0.6, 's04_1': 0.3, 's04_2': 0.7, 's05_0': 0.6, 's05_1': 0.3, 's05_2': 0.6, 's06_0': 0.8, 's07_0': 0.3, 's07_1': 0.6, 's08_0': 2.7}   # extra seconds after a line
