# LLM deep dive (Karpathy)

Source: [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI)

## Data and tokenization
- Pre-training data: web crawls (Common Crawl, indexing since 2007) filtered by URL blocklists, text extraction, language filtering, deduplication and removal of personal data. FineWeb is about 44 TB, 15 trillion tokens. The language mix affects how good the model is in each language.
- Neural networks need a one-dimensional sequence from a finite set of symbols. Byte pair encoding merges frequent byte pairs into new symbols; GPT-4 uses 100,277 tokens. Tokenization is case- and space-sensitive.

## Pre-training and the neural network
- The network takes a window of tokens (the context, up to a maximum length) and outputs a probability for every possible next token.
- Training nudges the parameters so the actual next token becomes more likely; the "loss" should fall.
- Internals: a Transformer, a fixed, stateless mathematical function (embeddings, attention, multi-layer perceptron, softmax) with billions of parameters.
- Compute: GPUs such as the H100, rented in clusters, which drives demand for Nvidia. GPT-2 (2019): 1.6 billion parameters, 1,024-token context, about 100 billion training tokens, around 40,000 dollars then and far cheaper now.
- Inference: sample a token, append it, repeat. Parameters are frozen, output is stochastic.

## Base models
- A base model is an internet-document simulator: asked "what is 2+2" it just continues the text.
- Releasing a model means code (a few hundred lines) plus parameters (the valuable part); e.g. GPT-2, Llama 3.1 405B.
- Knowledge is a lossy compression of the internet: frequent facts are recalled better. Over-seen texts such as Wikipedia can be recited (regurgitation).
- Asked about events after the cutoff it guesses a plausible "parallel universe".
- In-context learning: a few-shot prompt (word pairs) makes it translate; a prompt formatted as a chat makes it act as an assistant.

## Post-training with conversations (SFT)
- Training continues on conversations instead of web pages; much shorter than pre-training (hours vs months).
- Special tokens mark whose turn it is.
- Human labelers write ideal answers following long labeling instructions (helpful, truthful, harmless; InstructGPT). Today LLMs draft much of the data and people edit.
- You are talking to a statistical simulation of a skilled labeler, not an all-knowing AI.

## LLM psychology
- Hallucinations: training answers to "Who is X?" are confident, so the model guesses confidently for unknown names.
- Fix 1 (Meta, Llama 3): generate questions from documents, ask the model several times, compare with the correct answer, and where it fails add "I don't know" examples.
- Fix 2: tools. The model emits special search tokens, results are pasted into the context window, and it answers with citations. Learned from examples.
- Parameters = vague recollection; context window = working memory. Paste the chapter to get a better summary.
- Self-knowledge: the model has no persistent self; its name comes from training examples or a hidden system message, otherwise it may claim to be ChatGPT.
- Tokens to think: a fixed, small amount of computation per token. An answer that states the result first is a bad training example; spread reasoning over intermediate steps, or use a code interpreter.
- Weak at counting and spelling (tokens, not characters): "strawberry". Swiss cheese: random holes such as 9.11 vs 9.9, possibly linked to Bible verse numbering.

## Reinforcement learning
- Textbook analogy: exposition = pre-training, worked examples = SFT, practice problems with answers only = RL.
- People do not know which solution path is easiest for the model, so it must discover it: sample many solutions, check the final answer, reinforce successful ones.
- DeepSeek-R1: responses grow longer, with re-checking and backtracking that no labeler wrote. It is open weights. Some products show only summaries of the reasoning, partly against distillation.
- Thinking models help on hard maths and code; for simple factual questions they are overkill.
- AlphaGo: imitating experts plateaus, RL surpasses humans (move 37).

## RLHF
- For unverifiable tasks (jokes, poems, summaries): humans rank several outputs; a separate reward model learns to score like them; RL optimises against it.
- Upside: works in any domain; ranking is easier than writing ideal answers.
- Downside: the reward model is a lossy simulation and gets gamed (nonsense such as "the the the" scoring top), so optimisation must be stopped early. Verifiable answers are much harder to game.

## Future and resources
- Multimodality (audio and images as tokens), agents that run longer tasks under supervision, computer use, research on learning at test time and longer contexts.
- Follow progress: LM Arena (can be gamed), AI News newsletter, X. Use models: provider sites, Together.ai for open weights, Hyperbolic for base models, LM Studio locally.
- Overall: use LLMs as tools, check their work, stay responsible for the result.

Be able to explain: the three training stages; why hallucinations happen and two fixes; parameters vs context window; why reasoning needs tokens; RL vs RLHF.

Note (not from the video): recorded in early 2025, so statements about which companies offer reasoning models and leaderboard positions are outdated.
