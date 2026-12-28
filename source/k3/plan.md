# Kimi K3, the full video (arXiv 2607.24653v2)
Example that goes through the whole video: someone asks for a small web shop, "all prices in euros", and the model works on it for hours.
Order of the paper: introduction, architecture (2), pre-training (3), post-training (4), infrastructure (5), tests (6), case studies (7).
The problem comes before each idea: long text -> KDA and Gated MLA; many layers -> Attention Residuals; many experts -> Stable LatentMoE (exploding numbers, uneven work); how it must look -> native vision; how to work -> nine specialists and one student.
Numbers come from Table 1, 2, 3 and 5, Figures 5, 7 and 13, and Section 7.
Left out: details of the kernels, the memory management in training, the sandbox system, 4-bit weights, the draft model, the knowledge graph for tasks, the cyber security tests, most single benchmarks.
