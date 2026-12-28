# An approved preview (history of learning from feedback). Copy the simplicity and pacing, not the scenes.
from say import build
S=build([
("s00",["How do language models learn from feedback? Here's how it changed, from 2022 to 2026."]),
("s01",["It's always the same loop. The model tries. Something scores the answer. And the model learns from it.","What changed over the years is who gives the score, and how the model learns from it."]),
("s02",["In 2022, people ranked the answers. A second model learned what they prefer, and then scored new answers. This is called RLHF."]),
("s03",["In 2023, DPO made it simpler. The model learns directly from pairs: a better answer, and a worse one. No scoring model needed."]),
("s04",["In 2024, programs became the judge. For math and code, they can check if an answer is right.","And with GRPO, the model answers the same question several times, and learns from the answers that did better than the rest."]),
("s05",["In 2025, researchers fixed what went wrong. Models had stopped trying new things, and wrong answers grew longer and longer."]),
("s06",["Then came agents. Now the model uses tools, step by step. It runs tests, reads files, and fixes code. And one score at the end has to teach it all of those steps."]),
("s07",["And in 2026, Kimi K3 brought many of these ideas together. Nine specialists were trained first. Then they became the teachers of one single model."]),
("s08",["From people, to programs, to teachers. The full video walks through each step, following the article by Gaurav."]),
],{'Gaurav':'Gaurav','DPO':'D P O'})
