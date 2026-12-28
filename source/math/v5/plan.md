One thread: how do you get down a hill in fog? One picture: the hill, with a ball (a weight) on it. Title paper: 1706.03762.
1. walker in fog feels the slope, small step down -> fog lifts, walker becomes a weight, height = error. how does it find the way down?
2. same hill: the slope here (gradient), one step, then more steps. how big should a step be?
3. same hill, learning rate slider: too small, too large, in between. but is the slope always right?
4. same hill from above, like a hiking map: straight path -> zigzag, rough slopes -> heavy ball, momentum. one step size for every direction?
5. two weights, two hills, steep and flat: same rate, unequal steps -> Adam divides by the usual slope, similar steps. full steps right from the start?
6. the hill again, step sizes as bars below: small, growing (warm-up), shrinking. is a real model trained like this?
7. the bars become the curve of the Transformer (Section 5.3, Equation 3). it's still the walk down the hill.
8. in short. No later papers. Left out on purpose: weight decay, clipping, Muon, cosine decay.
