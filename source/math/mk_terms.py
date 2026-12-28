# term | plain name | paper:anchor:count:section ; ...   (read from the full text of each paper on arXiv)
import json
D='''
dot|Dot product|tf:S3.SS2.SSS1:15:3.2.1 Scaled Dot-Product Attention;t1:abstract:5:Abstract;t2:S5.SS4:6:5.4 Parameter-free projection;t5:S2.SS1:3:2.1 Linear Transformer
matmul|Matrix multiply|m19:S3:3:3 Model Parallel Transformers;m21:S2.SS3:10:2.3 Tensor Model Parallelism;muon:S3.SS4:32:3.4 Dynamics of Singular Spectrum;t4:S6:67:6 A Hardware-Efficient Algorithm;vllm:S4.SS6:4:4.6 Distributed Execution
activation|Activation curves and the feed-forward block|tf:S3.SS3:6:3.3 Position-wise Feed-Forward Networks;llama:S2.SS2.SSS0.Px2:5:2.2 SwiGLU activation function;m19:S3:14:3 Model Parallel Transformers;k3:S2.SS3.SSS2:19:2.3.2 Sigmoid Tanh Unit GLU;sw:S2.SS4:8:2.4 Improved Training Techniques
softmax|Softmax|tf:S3.SS4:7:3.4 Embeddings and Softmax;t1:S2.SS3:62:2.3 Linearized softmax;t2:S3.SS1:21:3.1 Self-Attention Without Softmax;moe:S2.SS1.SSS0.Px1:16:2.1 Softmax Gating;t4:S7.SS3.SSS0.Px1:28:7.3 Approximations to Softmax Attention
crossent|Cross-entropy (log loss)|m19:S3:6:3 Model Parallel Transformers;ouro:S3.SS1:5:3.1 LoopLM Architecture;rlp:S8.SS1:13:8.1 Proofs;dpo:S1:4:1 Introduction;clu:S5.SS4.SSS0.Px3:6:5.4 Vocabulary-stage imbalance
perplexity|Perplexity|moe:S5.SS1.SSS0.Px4:30:5.1 Low Computation, Varied Capacity;gptq:S5.SS0.SSS0.Px6:21:5 Language Generation;m19:S5.SS2:15:5.2 Language Modeling Results;awq:S5.SS2.SSS0.Px4:19:5.2 Quantization of multi-modal models;t3:S4.SS6.SSS2:12:4.6.2 Selective SSM
logits|Logits|muon:A4.SS0.SSS0.Px2:11:D Max Attention Logit;clu:S5.SS3:11:5.3 Microbenchmarks;m19:S3:3:3 Model Parallel Transformers;ouro:S4.SS5:4:4.5 Reinforcement Learning Attempts
backprop|Backpropagation|moe:S2.SS1.SSS0.Px3:6:2.1 Training the Gating Network;m21:S2.SS2.SSS1:21:2.2.1 Default Schedule;lt:S4.SS4:11:4.4 Gradient Propagation;m19:S3:6:3 Model Parallel Transformers;tt:S2.SS2.SSS1:5:2.2.1 Compute-memory trade-offs;ltitan:A3.SS2:6:C.2 The equivalence
gradient|Gradient|t1:S3.SS3.SSS1:20:3.3.1 Gradient Computation;zero:S5.SS2:45:5.2 Gradient Partitioning;lt:S4.SS4:43:4.4 Gradient Propagation;grpo:S5.SS2.SSS1.Px2:23:5.2.1 Gradient Coefficient;dpo:A1.SS4:8:A.4 Deriving the Gradient of the DPO Objective
sgd|Gradient descent|t7:S2.SS2.SSS0.Px2:5:2.2 DeltaNet as Online Gradient Descent;t6:S3.SS1:5:3.1 Gated Delta Rule;t5:S2.SS2:2:2.2 DeltaNet;wsp:S4:26:4 Can Gradient Descent Find These Weights?;lt:A4.SS2.SSS0.Px1:5:D.2 Gradient descent in the forward pass
adam|Adam|muon:S2.SS2.SSS0.Px3:80:2.2 Matching update RMS of AdamW;zero:S3.SS1:9:3.1 Optimizer States;ltitan:S4:215:4 Residual scaling;cmp:S3.SS1.SSS0.Px3:13:3.1 Which Parameters Use Muon;llama:S2.SS3:1:2.3 Optimizer
muon|Muon|muon:S3.SS2:135:3.2 Scaling Law of Muon;ltitan:S3:225:3 Revisit at matched budget;cmp:S3.SS1.SSS0.Px3:27:3.1 Which Parameters Use Muon;k3:S2.SS5:6:2.5 Per-Head Muon
lr|Learning rate|tf:S5.SS3:3:5.3 Optimizer;llama:S2.SS3:6:2.3 Optimizer;cmp:S3.SS2.SSS0.Px4:49:3.2 Learning Rate at a Larger Model Scale;t2:S4.SS2:6:4.2 Improving the Programming Instruction;ouro:S4.SS3.SSS0.Px5:22:4.3 Learning Rate Considerations
vanish|Vanishing and exploding signals|t3:A2.SS3:2:B.3 Relationship to RNNs;lt:A2.SS3:2:B.3 Gradient Truncation
warmup|Warm-up|tf:S5.SS3:3:5.3 Optimizer;llama:S2.SS3:1:2.3 Optimizer;m19:S4.SS2:1:4.2 Training Optimization;olmo:S3.SS2.SSS0.Px1:6:3.2 Architecture;loopie:S3.SS3:9:3.3 Learning Schedule
cosine|Cosine decay|llama:S2.SS3:1:2.3 Optimizer;k3:S3.SS2:6:3.2 Scaling Law;m19:S4.SS2:1:4.2 Training Optimization;olmo:S3.SS2.SSS0.Px1:4:3.2 Architecture;t5:A1.SS1:1:A.1 Hyperparameters
wdecay|Weight decay (AdamW)|muon:S2.SS2.SSS0.Px1:18:2.2 Weight Decay;llama:S2.SS3:1:2.3 Optimizer;t7:S2.SS2.SSS0.Px3:2:2.2 Gated DeltaNet as Weight Decay;ltitan:A3.SS2:12:C.2 The equivalence
clip|Gradient clipping|llama:S2.SS3:1:2.3 Optimizer;ds:S4.SS1.SSS3.Px2:3:4.1.3 Training Settings;m19:S4.SS2:1:4.2 Training Optimization;cmp:S3.SS2.SSS0.Px3:17:3.2 Batch-Size Warmup Is No Longer Necessary
batch|Batches and SGD|ouro:S4.SS3.SSS0.Px2:12:4.3 Batch Size Scaling;cmp:S3.SS2.SSS0.Px3:31:3.2 Batch-Size Warmup Is No Longer Necessary;t1:A3.SS2:9:C.2 Equalizing the batch size;loopie:S2.SS4.SSS0.Px1:24:2.4 Microbatch efficiency
residual|Residual connection|tf:S3.SS1.SSS0.Px1:5:3.1 Encoder;k3:S2.SS2:16:2.2 Attention Residuals;cmp:S2.SS2.SSS0.Px5:51:2.2 Gated Residual;ltitan:S4:118:4 Residual scaling;m19:S3:7:3 Model Parallel Transformers;ut:S2.SS1:3:2.1 The Universal Transformer
norm|Normalization|llama:S2.SS2.SSS0.Px1:4:2.2 Pre-normalization;tf:S3.SS1.SSS0.Px1:3:3.1 Encoder;m19:S2.SS2:9:2.2 Transformer Language Models;t5:S3.SS3.SSS0.Px1:9:3.3 Feature map and normalization;k3:S2.SS3.SSS1:14:2.3.1 Normalized LatentMoE
token|Tokens|llama:S2.SS1.SSS0.Px8:5:2.1 Tokenizer;olmo:S3.SS2.SSS0.Px3:6:3.2 Tokenizer;ds:S4.SS1.SSS1:14:4.1.1 Training Data and Tokenization;t10:S2.SS2.SSS0.Px1:13:2.2 Tokenizer Compression;sgl:A2.SS2:8:B.2 Tokenization Artifacts
embedding|Embeddings|tf:S3.SS4:12:3.4 Embeddings and Softmax;t10:S7.SS0.SSS0.Px1:49:7 N-gram Modeling and Embedding Scaling;cmp:S2.SS3.SSS1:34:2.3.1 Placement of the N-gram Embedding;m19:S3:11:3 Model Parallel Transformers;moe:S1.SS1:7:1.1 Conditional Computation
attention|Self-attention|tf:S4:34:4 Why Self-Attention;t1:S2.SS2:16:2.2 Understanding Self-Attention;t2:S3.SS1:9:3.1 Self-Attention Without Softmax;vllm:S2.SS1:5:2.1 Transformer-Based Large Language Models;t4:S4.SS1.SSS2:7:4.1.2 Self-Attention
qkv|Query, key, value|tf:S3.SS2:11:3.2 Attention;t5:S2.SS1:8:2.1 Linear Transformer;vllm:S2.SS1:4:2.1 Transformer-Based Large Language Models;k3:S2.SS1.SSS1:9:2.1.1 Kimi Delta Attention;ut:S2.SS1:3:2.1 The Universal Transformer
scale|Dividing by the square root of d|tf:S3.SS2.SSS1:11:3.2.1 Scaled Dot-Product Attention;ut:S2.SS1:2:2.1 The Universal Transformer;vllm:S2.SS1:4:2.1 Transformer-Based Large Language Models;t1:S3.SS1:2:3.1 Transformers
multihead|Many heads|tf:S3.SS2.SSS2:10:3.2.2 Multi-Head Attention;m19:S2.SS2:3:2.2 Transformer Language Models;t4:S7.SS2:23:7.2 Multihead Patterns;ut:S2.SS1:5:2.1 The Universal Transformer
rope|Positions and rotary|tf:S3.SS5:10:3.5 Positional Encoding;llama:S2.SS2.SSS0.Px3:5:2.2 Rotary Embeddings;t7:S6.SS1:32:6.1 Kimi Delta Attention as learnable position;ouro:S4.SS1:7:4.1 Transformer Architecture;olmo:S3.SS6.SSS4.Px1:9:3.6.4 RoPE extension
causal|Causal mask|t1:S3.SS3:36:3.3 Causal Masking;t4:A3.SS2:32:C.2 Autoregressive Masked Attention;vllm:S2.SS2:7:2.2 LLM Service and Autoregressive Generation
kvcache|KV cache|vllm:S4.SS2:94:4.2 KV Cache Manager;sgl:S3:53:3 Efficient KV Cache Reuse;v3:S2.SS1.SSS2:16:2.1.2 Reducing KV Cache with MLA;t9:abstract:19:Abstract;t7:abstract:6:Abstract;ouro:S5.SS4.SSS2:12:5.4.2 KV Cache Sharing
linattn|Linear attention|t1:S3:37:3 Linear Transformers;t2:S4:40:4 Analysing and Improving Linear Transformers;t5:S2.SS2:52:2.2 DeltaNet;t6:S2.SS1:17:2.1 Linear Attention with decay;t7:S7.SS1.SSS0.Px1:41:7.1 Linear Attention
recurrence|Recurrence|t1:S3.SS4:17:3.4 Transformers are RNNs;t5:S5.SS1:43:5.1 DeltaNet vs. State Space Models;t9:S4.SS0.SSS0.Px3:57:4 Recurrence controls the response mode;dory:S2:93:2 Latent Recurrent Models;ut:S4:34:4 Discussion
ssm|State space models|t3:S2:17:2 State Space Models;t4:S3.SS3:79:3.3 State Space Models are Semiseparable Matrices;t5:S5.SS1:8:5.1 DeltaNet vs. State Space Models
gate|Gates|t3:S3.SS5.SSS1:44:3.5.1 Connection to Gating Mechanisms;t6:S3.SS1:89:3.1 Gated Delta Rule;moe:S2.SS1.SSS0.Px3:63:2.1 Training the Gating Network;t7:S5.SS2.SSS0.Px1:46:5.2 Output gate;cmp:S2.SS2.SSS0.Px5:62:2.2 Gated Residual
delta|Delta rule|t5:S2.SS2:90:2.2 DeltaNet;t6:S3.SS1:119:3.1 Gated Delta Rule;t2:S4.SS2:5:4.2 Improving the Programming Instruction;t7:S2.SS2.SSS0.Px3:23:2.2 Gated DeltaNet as Weight Decay
params|Counting parameters|m21:S5.SS4.SSS1:33:5.4.1 Tensor versus Pipeline Parallelism;zero:S9:15:9 Step Towards 1 Trillion Parameters;lc:S3.SS3:17:3.3 Model configurations;clu:S3.SS4:19:3.4 Sparsity and Expert Split;sw:S2:14:2 Switch Transformer
flops|FLOPs|clu:S2.SS1:143:2.1 From Hardware Budget to Model;m21:Ax1:20:Appendix, Floating-Point Operations;t10:S3.SS1.SSS0.Px1:19:3.1 Compute-matched formulation;sparse:S3.SS2:24:3.2 FLOPs Accounting;chess:A4:16:D FLOP Estimation
scaling|Scaling laws|clu:S8.SS0.SSS0.Px1:81:8 MoE Scaling Laws;chess:S3.SS3:50:3.3 Can Pretraining Properties Predict;smelt:S2.SS0.SSS0.Px3:17:2 Scaling laws;muon:S3.SS2:17:3.2 Scaling Law of Muon;t3:S4.SS2.SSS1:20:4.2.1 Scaling Laws;t7:S5.SS3:7:5.3 Scaling Law of Kimi Linear
moe|Mixture of experts|moe:S2:160:2 The Structure of the Mixture-of-Experts Layer;ds:S2:74:2 Preliminaries: Mixture-of-Experts;sw:S2.SS3:38:2.3 Putting It All Together;clu:S3.SS2:131:3.2 MoE Layer;v3:S2.SS2:30:2.2 Cost-Effectiveness of MoE Models;sparse:S2.SS2:116:2.2 Sparse Mixture-of-Experts
router|Router|sw:S2.SS1:58:2.1 Simplifying Sparse Routing;clu:S3.SS3:49:3.3 Routing and Load Balancing;k3:S2.SS3.SSS3:34:2.3.3 Quantile Balancing;v3:S4.SS3:15:4.3 Node-Limited Routing;dory:S3.SS4.SSS0.Px2:25:3.4 Cross-loop route replay
balance|Load balancing|moe:Ax1.SS1:5:Appendix, A Load-Balancing Loss;sw:S2.SS2:14:2.2 Efficient Sparse Routing;ds:S3.SS3:4:3.3 Load Balance Consideration;clu:S3.SS3:18:3.3 Routing and Load Balancing;tri:S4.SS10:5:4.10 MoE Load-Balancing Robustness
quant|Quantization|gptq:S3.SS0.SSS0.Px2:123:3 Optimal Brain Quantization;awq:S3.SS2:151:3.2 Protecting Salient Weights;v3:S3.SS1.SSS2:18:3.1.2 Suggestions;k3:S4.SS1.SSS4.Px1:11:4.1.4 Quantization-Aware Post-Training
lowprec|Fewer bits (FP8, INT8, half precision)|v3:S3.SS1:42:3.1 FP8 Mixed-Precision Training;awq:S3.SS1:57:3.1 Preserving 1% Salient Weights;sw:S2.SS4:18:2.4 Improved Training Techniques;tt:S2.SS2.SSS4:20:2.2.4 Mixed precision;zero:S3.SS1:14:3.1 Model States
dataparallel|Data parallel|m21:S2.SS1:31:2.1 Data Parallelism;tt:S2.SS1.SSS2:12:2.1.2 Fully Sharded Data Parallel;zero:S7.SS1:27:7.1 Data Parallel Communication;sw:S5.SS1:9:5.1 Data Parallelism;mega:S2:16:2 Background
tensorparallel|Tensor parallel|m19:S3:62:3 Model Parallel Transformers;m21:S2.SS3:66:2.3 Tensor Model Parallelism;tt:S2.SS1.SSS3:13:2.1.3 Tensor Parallel;t4:S8.SS1:14:8.1 Tensor Parallel;sw:S5.SS2:6:5.2 Model Parallelism
pipeline|Pipeline parallel|m21:S5.SS3:25:5.3 Pipeline Parallelism;tt:S2.SS1.SSS4:5:2.1.4 Pipeline Parallel;mega:S2:13:2 Background;zero:S2.SS1:3:2.1 Data, Model and Pipeline Parallelism
allreduce|All-reduce and friends|zero:S7.SS1:25:7.1 Data Parallel Communication;m21:S2.SS3:17:2.3 Tensor Model Parallelism;v3:S5.SS1.SSS2:23:5.1.2 Performance Analysis;mega:S3.SS2:11:3.2 Communication Overlapping;tri:S3.SS1.SSS0.Px3:38:3.1 Sub-node benchmarking
reward|Reward|r1:S2.SS2:113:2.2 Reward Design;tulu:S6:82:6 RL with Verifiable Rewards;ig:S3.SS5.SSS0.Px2:60:3.5 Reward modeling;grpo:S5.SS2.SSS3.Px3:66:5.2.3 Reward Function;dapo:S3.SS4:29:3.4 Overlong Reward Shaping;rlp:S2.SS2:72:2.2 Information-gain reward
expected|Expected value|drg:A1:21:A Policy Gradient Derivations;dpo:A1.SS1:24:A.1 Deriving the Optimum;grpo:S4.SS1.SSS1:15:4.1.1 From PPO to GRPO;dapo:S2.SS1:7:2.1 Proximal Policy Optimization;sao:S2:5:2 Preliminaries
polgrad|Policy gradient|ppo:abstract:9:2.1 Policy Gradient Methods;drg:A1:5:A Policy Gradient Derivations;dapo:S3.SS3:4:3.3 Token-Level Policy Gradient Loss;mm:S3.SS1:4:3.1 Efficient RL Scaling with CISPO;gig:A3:3:C Unbiasedness
advantage|Baseline and advantage|gig:S4.SS2:37:4.2 Step Relative Advantages;grpo:S4.SS1.SSS1:9:4.1.1 From PPO to GRPO;sao:S3.SS2:30:3.2 Reducing Off-Policy;dapo:S2.SS1:4:2.1 Proximal Policy Optimization;ppo:abstract:5:5 Algorithm;r1:A1.SS3:6:A.3 A Comparison of GRPO and PPO
ratio|Ratio and clipping|ppo:abstract:9:3 Clipped Surrogate Objective;sao:S3.SS1:14:3.1 Stabilizing Asynchronous RL;dapo:S2.SS1:4:2.1 Proximal Policy Optimization;mm:S3.SS1:4:3.1 Efficient RL Scaling with CISPO;olmo:S4.SS4.SSS1:5:4.4.1 OlmoRL Algorithmic Details
kl|KL divergence|dpo:S6.SS1:27:6.1 How well can DPO optimize the RLHF objective;ig:A5.SS7:19:E.7 Optimal KL reward coefficient;grpo:S4.SS1.SSS1:9:4.1.1 From PPO to GRPO;tulu:S6.SS2.SSS1:29:6.2.1 Key Findings;ppo:abstract:9:4 Adaptive KL Penalty Coefficient;dapo:S2.SS3:5:2.3 Removing KL Divergence;t10:S6.SS1.SSS1:5:6.1.1 Accelerated Prediction Convergence
prefs|Preference pairs|dpo:S4:70:4 Direct Preference Optimization;ig:S3.SS5.SSS0.Px2:30:3.5 Reward modeling;tulu:S5.SS2.SSS1:91:5.2.1 From Prompts to Preference Data;olmo:S5.SS5.SSS0.Px2:41:5.5 High contrast in preference pairs
distill|Distillation|sw:S4.SS2:32:4.2 Distillation;r1:A6:53:F DeepSeek-R1 Distillation;mp:S3.SS2.SSS2:28:3.2.2 Top-k distillation;k3:S4.SS1.SSS3:7:4.1.3 Multi-Teacher On-Policy Distillation
sft|Supervised fine-tuning|ig:S3.SS5.SSS0.Px1:39:3.5 Supervised fine-tuning;tulu:S4:169:4 Supervised Finetuning;chess:S2.SS2:126:2.2 Supervised Fine-Tuning;k3:S4.SS1.SSS1:10:4.1.1 Supervised Fine-Tuning
entropy|Entropy|ouro:S3.SS3:26:3.3 Learning an Entropy-Regularized Objective;dapo:S4.SS3:20:4.3 Training Dynamics;sparse:S4.SS2:11:4.2 Early Exit Evaluation;muon:S3.SS4:8:3.4 Dynamics of Singular Spectrum
speculative|Speculative decoding|think:S6.SS0.SSS0.Px4:13:6 Combining speculative decoding and KV sharing;k3:S4.SS1.SSS4.Px2:3:4.1.4 Draft Model Fine-Tuning;ouro:S7.SS3.SSS0.Px1:3:7.3 Built-in draft model
chinfer|Chain of thought|grpo:S4.SS2:18:4.2 Training and Evaluating DeepSeekMath-RL;r1:A8.SS1:16:H.1 Chain-of-thought Reasoning;think:S2.SS0.SSS0.Px2:5:2 Simulating chain-of-thought;lt:A4.SS2.SSS0.Px5:5:D.2 Simulation of chain-of-thought
init|Starting weights|sw:S2.SS4:1:2.4 Improved Training and Fine-Tuning Techniques;t3:S4.SS6.SSS2:1:4.6.2 Selective SSM;clu:A1.SS1.SSS0.Px4:1:A Initialization
attnres|Gated and attention residuals|k3:S2.SS2:1:2.2 Attention Residuals;cmp:S2.SS2.SSS0.Px5:1:2.2 Gated Residual
dropout|Dropout|tf:S5.SS4.SSS0.Px1:1:5.4 Residual Dropout;sw:S2.SS4:1:2.4 Improved Training and Fine-Tuning Techniques;m19:A2.SS2:1:B.2 Model Parallel Random Number Generation
smooth|Label smoothing|tf:S5.SS4.SSS0.Px2:1:5.4 Label Smoothing
overfit|Overfitting and validation loss|scal:S4.SS2.SSS0.Px2:1:4.2 From scratch, the same depth without shared weights overfits;ig:S3.SS5.SSS0.Px1:1:3.5 Supervised fine-tuning;sw:S2.SS4:1:2.4 Improved Training and Fine-Tuning Techniques;loopie:S4.SS1.SSS0.Px2:1:4.1 Pre-training-scale optimization
bpe|Byte pair encoding and vocabulary|llama:S2.SS1.SSS0.Px8:1:2.1 Tokenizer;tf:S5.SS1:1:5.1 Training Data and Batching;ds:S4.SS1.SSS1:1:4.1.1 Training Data and Tokenization;interplay:A1.SS3.SSS2:1:A.3.2 Tokenizer and Input Representation
gqa|Shared keys and values (GQA, MQA)|v3:S2.SS1.SSS2:1:2.1.2 Reducing KV Cache with MLA;cmp:S2.SS1.SSS2.Px4:1:2.1.2 Implementation Details;t7:S4.SS0.SSS0.Px3:1:4 No Position Encoding for MLA Layers
mla|Latent attention (MLA)|v3:S2.SS1.SSS2:1:2.1.2 Reducing KV Cache with MLA;k3:S2.SS1.SSS2:1:2.1.2 Gated MLA;t7:S5.SS5.SSS1.Px1:1:5.5.1 Pretrain results
prefill|Prefill and decoding|t9:S1:1:1 Introduction;mp:S3.SS3:1:3.3 Infrastructure;ouro:S5.SS4.SSS2.Px1:1:5.4.2 Prefilling Phase
prefix|Prefix sharing|sgl:S3:1:3 Efficient KV Cache Reuse with RadixAttention;vllm:S4.SS4:1:4.4 Application to Other Decoding Scenarios;k3:S5.SS4.SSS1:1:5.4.1 KDA-Aware Prefix Cache Management
paging|Paged attention|vllm:S4.SS1:1:4.1 PagedAttention
chinchilla|Chinchilla balance|llama:S1:1:1 Introduction;smelt:S2.SS0.SSS0.Px3:1:2 Scaling laws;chess:S3.SS3:1:3.3 Can Pretraining Properties Predict
bf16|BF16|sw:S2.SS4:1:2.4 Improved Training and Fine-Tuning Techniques;v3:S3.SS2:1:3.2 LogFMT Communication Compression;muon:S2.SS2.SSS0.Px1:1:2.2 Weight Decay
int4|INT4 and other 4-bit formats|awq:S1:1:1 Introduction;gptq:S5.SS0.SSS0.Px6:1:5 Language Generation;k3:S4.SS1.SSS4.Px1:1:4.1.4 MXFP4 Quantization-Aware Post-Training
qat|Quantization-aware training|k3:S4.SS1.SSS4.Px1:1:4.1.4 MXFP4 Quantization-Aware Post-Training
recomp|Recomputation (checkpointing)|m21:S5.SS6:1:5.6 Activation Recomputation;tt:A2.SS6:1:B.6 Activation checkpointing;vllm:S7.SS3:1:7.3 Comparing Recomputation and Swapping
zeroterm|ZeRO (sharding)|zero:S5.SS1:1:5.1 Optimizer State Partitioning;tt:S2.SS1.SSS2:1:2.1.2 Fully Sharded Data Parallel
temp|Temperature and sampling|llama:S3.SS5:1:3.5 Code generation;olmo:S4.SS1.SSS1:1:4.1.1 Evaluation Details;dpo:S6.SS1:1:6.1 How well can DPO optimize the RLHF objective;k3:S6.SS1.SSS3:1:6.1.3 Evaluation Configurations
topp|Top p|olmo:S4.SS1.SSS1:1:4.1.1 Evaluation Details;k3:S6.SS1.SSS3:1:6.1.3 Evaluation Configurations
greedy|Greedy decoding|llama:S5.SS1:1:5.1 RealToxicityPrompts
rewardmodel|Reward model|ig:S3.SS5.SSS0.Px2:1:3.5 Reward modeling;r1:S3.SS1.SSS0.Px1:1:3.1 Helpful Reward Model;dpo:S1:1:1 Introduction;grpo:S5.SS2.SSS3.Px3:1:5.2.3 Reward Function
value|Value network|grpo:S4.SS1.SSS1:1:4.1.1 From PPO to GRPO;sao:S3.SS2:1:3.2 Reducing Off-Policy with Single Rollout;ig:A3.SS4:1:C.4 Details of RLHF training;dapo:S2.SS1:1:2.1 Proximal Policy Optimization
gae|Advantage estimate (GAE)|dapo:S2.SS1:1:2.1 Proximal Policy Optimization;sao:A1.SS1:1:A.1 RL with Agentic Step as Action
hacking|Reward hacking|r1:A2.SS5:1:B.5 Reward Hacking;interplay:S6:1:6 Mitigating Reward Hacking via Process Supervision;k3:S4.SS2.SSS4:1:4.2.4 Kernel Optimization Tasks;dapo:S2.SS4:1:2.4 Rule-based Reward Modeling
opd|On-policy distillation|mp:S1:1:1 Introduction;k3:S4.SS1.SSS3:1:4.1.3 Multi-Teacher On-Policy Distillation
voting|Voting over several answers|llama:S3.SS4:1:3.4 Mathematical reasoning;r1:A5.SS4:1:E.4 An Analysis on CoT Length;grpo:abstract:1:Abstract
testtime|Thinking longer (test-time compute)|r1:A5.SS4:1:E.4 An Analysis on CoT Length;k3:S1:1:1 Introduction;mm:S1:1:1 Introduction;think:S6:1:6 Recurrence and Test-Time Scaling
group|Group average (GRPO)|grpo:S4.SS1.SSS1:1:4.1.1 From PPO to GRPO;drg:S3.SS1:1:3.1 GRPO Leads to Biased Optimization;dapo:S2.SS2:1:2.2 Group Relative Policy Optimization;sao:S2:1:2 Preliminaries;gig:S4.SS1:1:4.1 Episode Relative Advantages
verif|Rewards you can check (RLVR)|r1:S2.SS2:1:2.2 Reward Design;tulu:S6:1:6 Reinforcement Learning with Verifiable Rewards;dapo:S2.SS4:1:2.4 Rule-based Reward Modeling;olmo:S2.SS2:1:2.2 Post-training
credit|Credit for single steps|gig:S4.SS2:1:4.2 Step Relative Advantages;sao:S3.SS2:1:3.2 Reducing Off-Policy with Single Rollout
loops|Looped layers|ut:S2.SS1:1:2.1 The Universal Transformer;ouro:S3.SS1:1:3.1 LoopLM Architecture;think:S3:1:3 Predictive Refinement and Stepwise Reasoning;dory:S2:1:2 Latent Recurrent Models;lc:S3.SS1:1:3.1 Blocks and passes
halting|Halting (when to stop)|halt:S1:1:1 Introduction;ut:S2.SS2:1:2.2 Dynamic Halting;ouro:S3.SS2:1:3.2 Adaptive Computation via Gating Mechanism;sparse:S1:1:1 Introduction;lt:A3.SS2:1:C.2 Halting Rules and Diagnostic Signals
latent|Thinking without words|ouro:S6.SS3:1:6.3 Discussion;think:S2.SS0.SSS0.Px2:1:2 Simulating chain-of-thought in latent space;lt:A4.SS2.SSS0.Px5:1:D.2 Simulation of chain-of-thought
'''
P={k:(u[0].split('/')[-1],n,y) for k,n,y,u in json.load(open('/tmp/papers.json')) if u}
VER={'2510.25741':'v4','2607.16097':'v2'}
out={}
for l in D.strip().split('\n'):
    t,name,r=l.split('|'); L=[]
    for e in r.split(';'):
        k,a,c,s=e.split(':',3); pid,n,y=P[k]
        L.append(dict(key=k,paper=n,year=y,count=int(c),section=s,url=f'https://arxiv.org/abs/{pid}' if a=='abstract' else f'https://arxiv.org/html/{pid}{VER.get(pid,"")}#{a}'))
    out[t]=dict(name=name,uses=L)
json.dump(out,open('/home/stickbot/Downloads/research-videos/source/math/terms.json','w'),ensure_ascii=False,indent=1)
print(len(out),'terms',sum(len(v['uses']) for v in out.values()),'links',len({e['key'] for v in out.values() for e in v['uses']}),'papers')
g={}
for v in out.values():
    for e in v['uses']:
        if '#' in e['url']: a,b=e['url'].split('html/')[1].split('#'); g.setdefault(a,set()).add(b)
print(' '.join(a+':'+','.join(sorted(b)) for a,b in g.items()))
