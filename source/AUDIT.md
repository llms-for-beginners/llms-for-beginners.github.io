# Audit of the 30 concept videos (27 December 2026)

## Status

All 30 are redone and rendered. See `REPORT.md` and `DONE.md`. The table below describes the old versions.

Read by Claude: every line of `script.py`, the text in `scenes.py`, and a picture of every spoken step from the finished video. Scores come from `attention_score.py`.

- **Too slow to follow:** pictures under 75% of the time a viewer needs, out of all pictures. In brackets: the lowest score.
- **Crowded:** pictures with more than 7 new parts at once.
- **Leads on:** slides that end with a question for the next one.
- **Later papers** also covers other papers that the title paper does not mention.

You said to keep going overnight without waiting for your OK, so work started from this table.

| Video (label on the page) | Folder | Stay with this paper | Later papers to take out | Too fast | Crowded | Leads on | Other problems | Plan |
|---|---|---|---|---|---|---|---|---|
| Dot product | v1 | Transformer | Transformers are RNNs (2020) | 3 of 11 (50%) | 0 | 0 of 7 | Calculations read out. Jumps from films to words. Rule and paper slides too fast | **Redo.** Films all the way through, numbers on screen, end on the query and key score of the Transformer |
| A layer, a curve | v2 | Transformer | GeLU, SwiGLU, LLaMA, Megatron | 5 of 11 (47%) | 0 | 0 of 7 | Two worked calculations read out. GeLU and SwiGLU are side topics | **Redo.** Judges and cake all the way through, one curve (ReLU), end on the Transformer’s small network |
| Softmax and loss | v3 | Transformer | First mixture of experts, Megatron, GPTQ | 5 of 10 (61%) | 2 | 0 of 7 | Six lines of read-out numbers. e and logarithm not explained | **Redo.** One sentence all the way through, end on softmax over the next word in the Transformer |
| The chain rule | v4 | First mixture of experts (2017) | Megatron on clusters, ZeRO, Transformers are RNNs | 4 of 9 (33%) | 2 | 0 of 7 | Second calculation only checks the first. Title paper never shown. Vanishing slide repeats Shortcuts | **Redo.** One small network, nudge and chain rule, end on how that paper trains router and experts together |
| Gradient descent | v5 | Transformer (title paper was Muon) | LLaMA, Kimi K3, Muon | 5 of 14 (64%) | 0 | 0 of 9 | Seven topics in a row, many numbers. Decay, clipping and Muon side by side | **Redo.** One hill: slope, step size, heavy ball, own step per weight, warm-up. End on the Transformer’s optimizer |
| Shortcuts | v6 | Transformer | none any more | 0 of 11 (76%) | 0 | 6 of 7 | Rendered again on 27 December. Finished video looked at: no Qwen, Kimi or Switch | **Nothing.** Waits for your review |
| Normalization | v7 | LLaMA | Megatron’s BERT result, Ouro, sandwich | 2 of 8 (64%) | 0 | 0 of 6 | Songs drawn equally loud from the start. Three calculations read out | **Redo.** Loud and quiet song all the way through, end on RMSNorm before each layer in LLaMA |
| Overfitting | v8 | Transformer | InstructGPT, looped models | 2 of 9 (67%) | 1 | 0 of 6 | Fine-tuning detour. Loss numbers read out. Paper slide is text only | **Redo.** Student and exam all the way through, end on dropout and label smoothing in the Transformer |
| Embeddings | v9 | LLaMA | Ouro | 3 of 7 (57%) | 3 | 0 of 6 | Example changes three times. All bricks and table rows appear at once | **Redo.** One word from letters to pieces to table row, end on LLaMA’s tokens for digits and unknown signs |
| Attention | v10 | Transformer | What attention recalls (2026) | 5 of 13 (49%) | 2 | 0 of 9 | Percentages read out. Query and key slides too fast | **Redo.** Keep the story, fewer spoken numbers, parts one by one, end on the paper’s formula and mask |
| Many heads | v11 | Transformer | Grouped, multi query and latent attention, DeepSeek-V3, Kimi K3 | 3 of 7 (69%) | 4 | 0 of 6 | Half of it is a second topic: saving memory | **Redo.** Only many heads: readers, split, look, join. End on Figure 2 of the paper |
| Rotary positions | v12 | LLaMA | YaRN, Kimi Linear, Olmo 3 | 3 of 8 (60%) | 1 | 0 of 6 | No reason given for changing from waves to rotary. Angles read out | **Redo.** Order problem, waves as the earlier way, turning arrow, many speeds. End on rotary in LLaMA |
| KV cache | v13 | vLLM | SGLang, Kimi Linear | 9 of 12 (44%) | 3 | 0 of 7 | Memory sums read out. 9 of 12 pictures too fast. Paper’s block table missing | **Redo.** One chat all the way through, end on the block table of the paper |
| Linear attention | v14 | Transformers are RNNs | Fast weight programmers, Kimi Linear, blur | 10 of 17 (43%) | 2 | 6 of 10 | Story is good. 10 of 17 pictures too fast | **New slide and pauses.** Keep the story, new ending with only this paper, pauses, fewer cells at once |
| Gates and delta | v15 | Gated Delta Networks (title paper was Mamba) | Kimi Linear. Mamba’s paper has no delta rule | 5 of 10 (28%) | 2 | 0 of 7 | Three topics. Every step is a calculation. Mamba’s A is not chosen per word, as we say | **Redo.** One memory: gate, then delta rule, then both together, as in that paper. It also compares with Mamba |
| Counting | v16 | Megatron on clusters | ZeRO | 6 of 11 (60%) | 2 | 0 of 7 | Every multiplication read out | **Redo.** Say the idea, leave the numbers on screen, end on the paper’s own count |
| Scaling laws | v17 | LLaMA | Muon, Understanding Reasoning | 2 of 10 (65%) | 0 | 0 of 7 | Double-both slide is a side calculation. Text-only slide | **Redo.** Keep the straight line, balance, and why LLaMA trains longer |
| Mixture of experts | v18 | Switch Transformers | DeepSeekMoE, small and shared experts | 5 of 11 (48%) | 2 | 0 of 7 | Adding up expert answers read out. Teaches two experts, the paper uses one | **Redo.** Router picks one expert, crowding, the limit and extra loss. End on Switch |
| Quantization | v19 | GPTQ | AWQ, DeepSeek-V3, Kimi K3, FP8, training with rounding | 2 of 11 (54%) | 2 | 0 of 7 | Nearly every line has numbers. Format list is a side topic | **Redo.** Ruler all the way through: round, one big number spoils it, groups, pass the error on. End on GPTQ |
| Splitting | v20 | Megatron-LM (2019) | ZeRO, later Megatron, TorchTitan | 5 of 10 (39%) | 2 | 0 of 7 | Memory sums read out. ZeRO is a side topic | **Redo.** Copy, line up, or cut one multiplication. End on the two cuts in Megatron-LM |
| Choosing a word | v21 | LLaMA | Olmo 3, Ouro, speculative decoding | 4 of 10 (63%) | 2 | 0 of 6 | Second topic (speed). Percentages read out | **Redo.** One sentence, dice, bolder or safer, cut off the rest. End on LLaMA’s settings |
| Entropy and KL | v22 | PPO | InstructGPT, DAPO, Ouro | 2 of 11 (54%) | 1 | 0 of 7 | Calculations read out in every slide. Cross-entropy detour | **Redo.** Two towns all the way through: surprise, then how far two forecasts differ, then the leash in PPO |
| Fine-tuning | v23 | DeepSeek-R1 (title paper was InstructGPT) | Kimi K3, Switch, on-policy distillation | 1 of 9 (50%) | 0 | 0 of 6 | InstructGPT has no distillation at all. Three topics | **Redo.** Cook and chef: copy good answers, then learn from a big model’s answers. Both are in R1 |
| Policy gradient | v24 | PPO | GRPO, DAPO, DeepSeek-R1 | 5 of 11 (58%) | 0 | 0 of 7 | Step sums read out. Luck slide too fast | **Redo.** Cook and guests all the way through, end on the starting rule in the PPO paper |
| PPO | v25 | PPO | InstructGPT, DAPO, MiniMax-M1 | 3 of 10 (65%) | 1 | 0 of 7 | Sums read out. We say the model stops at the limit, the paper only says there is no more gain | **Redo.** Guitar, ratio, limit, bad answers, value network. End on the paper’s Figure 1 |
| DPO and pairs | v26 | DPO | Tülu 3, Olmo 3, InstructGPT | 8 of 14 (38%) | 2 | 0 of 7 | Few numbers, good story. 8 of 14 pictures too fast | **New slide and pauses.** Keep the story, new last slide with only DPO, pauses, parts one by one |
| Step by step | v27 | Chain of thought (2022) | DeepSeek-R1-Zero, MiniMax-M1, loops | 8 of 13 (40%) | 3 | 0 of 7 | Voting is a second topic from another paper. 8 of 13 too fast | **Redo.** One sum, step by step, end on that paper’s example and result |
| GRPO | v28 | DeepSeek-R1 (title paper was DeepSeekMath) | Dr. GRPO, Tülu 3 | 9 of 12 (48%) | 0 | 0 of 7 | DeepSeekMath used a learned reward model, not a program check. R1 uses GRPO with checks. 9 of 12 too fast | **Redo.** Test and class average all the way through, end on R1 |
| Credit for steps | v29 | GiGPO | SAO, Interplay | 7 of 11 (36%) | 4 | 0 of 7 | Other ways listed after the main point. 7 of 11 too fast | **Redo.** Cake, discounting, two tries at the same page. End on GiGPO’s groups |
| Loops | v30 | Universal Transformers | Ouro, Halting Heads, loops as reasoning | 12 of 14 (25%) | 1 | 0 of 7 | Thinking slide and series summary are extra topics. 12 of 14 too fast | **Redo.** Read it again, same layers, stop early, the price. End on Universal Transformers |

## Renders

Only Shortcuts had a script newer than its video. It was rendered again on 27 December, and the finished video was looked at. All other old videos match their scripts.

## Four videos get another title paper

- **Gradient descent:** the Transformer, because it uses Adam with warm-up. The Muon paper does not cover most of this idea.
- **Gates and delta:** Gated Delta Networks, because it has the gate and the delta rule. The Mamba paper has no delta rule.
- **Fine-tuning:** DeepSeek-R1, because it has both fine-tuning and distillation. InstructGPT has no distillation.
- **GRPO:** DeepSeek-R1, because it uses GRPO with answers that a program can check. DeepSeekMath used a learned reward model.

The page may still link these four to the old paper.
