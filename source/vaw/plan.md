Thread: a laptop without internet should run a language model. Which numbers of the model must stay good when it shrinks? Main picture: signals, the columns of weights they meet, and the mistakes in the answer.
1. the model is far too big for the laptop. How does it get smaller?
2. rounding every weight: the model gets clearly worse. Are all mistakes equally bad?
3. no: keep 1 in 100, the ones that meet strong signals. What are these signals?
4. a strong signal makes a small mistake loud. Why not keep those weights exact?
5. two kinds of numbers are hard to build for. Can they be protected in another way?
6. scale up before rounding, signal down. How far? 7. twice is best in the test. Who finds the amount?
8. AWQ tries 20 settings. In code? 9. one loop. How good is it?
10. closest to the original. But it needs a sample text: what if that doesn't fit?
11. it depends less on the sample. Also with pictures? 12. yes. Is it fast too?
13. with TinyChat: faster, and the laptop can run it. Even smaller? 14. 2 bits: the limit. 15. in short.
