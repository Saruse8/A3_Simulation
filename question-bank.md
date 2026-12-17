# Question bank

Drafted by AI from `knowledge/`; review pending. Grading: judge the meaning, not the wording. Only **Must have** points are required; **Bonus** never lowers a grade. Accept any correct point that a source in `knowledge/` gives, and what the video says where it simplifies. 'Note (not from the video)' lines are never required. Ask one question at a time and never show this file during an interview.

## Q01 · basic · sources: 01

**Question:** What is tokenization, and why do language models need it?

**Must have:**
- Text is turned into a one-dimensional sequence from a finite set of symbols
- Tokens are pieces of text (word, part of word, character), e.g. built by byte pair encoding

**Bonus:** Case and space sensitivity; GPT-4 has about 100k tokens

**Common mistake:** A token is always one word

**Review:** [LLM deep dive (Karpathy)](https://www.youtube.com/watch?v=7xTGNNLPyMI)

## Q02 · basic · sources: 01

**Question:** What is a base model, and how does it behave if you ask it a question?

**Must have:**
- The result of pre-training only
- It continues the document rather than answering as an assistant

**Bonus:** Few-shot or chat-formatted prompts can steer it

**Common mistake:** It already behaves like a chat assistant

**Review:** [LLM deep dive (Karpathy)](https://www.youtube.com/watch?v=7xTGNNLPyMI)

## Q03 · basic · sources: 02,03

**Question:** What is a foundation model and how does an LLM relate to it?

**Must have:**
- Pre-trained on large unlabeled data and adaptable to many tasks
- An LLM is a foundation model applied to text, including code

**Bonus:** Self-supervised; next-word prediction

**Common mistake:** Every AI model is a foundation model

**Review:** [How LLMs work](https://www.youtube.com/watch?v=5sLYAQS9sWQ); [AI, machine learning and generative AI](https://www.youtube.com/watch?v=qYNweeDHiyU)

## Q04 · basic · sources: 03

**Question:** How are AI, machine learning, deep learning and generative AI related?

**Must have:**
- Nested: AI contains ML, which contains deep learning
- Generative AI builds on deep learning foundation models and creates new content

**Bonus:** An example per level

**Common mistake:** AI and machine learning are the same thing

**Review:** [AI, machine learning and generative AI](https://www.youtube.com/watch?v=qYNweeDHiyU)

## Q05 · basic · sources: 04

**Question:** What does the attention mechanism in a transformer do?

**Must have:**
- Weighs which parts of the input are relevant to each other
- This gives each word its context

**Bonus:** No sequential processing as in RNNs, so training is parallel

**Common mistake:** The model reads strictly word by word like an RNN

**Review:** [Transformers](https://www.youtube.com/watch?v=ZXiruGOCn9s)

## Q06 · basic · sources: 05,30

**Question:** What is a context window?

**Must have:**
- The model's working memory: what it can attend to now, limited size
- Measured in tokens; holds prompt, history, documents, retrieved content

**Bonus:** Older material can drop silently

**Common mistake:** It is the same as the training data

**Review:** [Context windows](https://www.youtube.com/watch?v=-QVoIxEpFkM); [Course: Working Memory](https://www.youtube.com/watch?v=QJjt4wF4iHM)

## Q07 · basic · sources: 06

**Question:** What is a hallucination? Name one type.

**Must have:**
- Output that departs from fact or logic but sounds plausible
- One type: sentence, prompt or factual contradiction, or nonsense

**Bonus:** A cause

**Common mistake:** A hallucination is a software crash

**Review:** [Hallucinations](https://www.youtube.com/watch?v=cfqtFvWOfg0)

## Q08 · basic · sources: 08

**Question:** What is an embedding?

**Must have:**
- A numeric vector representing a word or text
- Similar meanings lie close together

**Bonus:** Learned from large corpora; hundreds of dimensions or more

**Common mistake:** It is just an ID number for a word

**Review:** [Embeddings](https://www.youtube.com/watch?v=wgfSDrqYMJ4)

## Q09 · basic · sources: 09

**Question:** What is a vector database used for?

**Must have:**
- Stores data as embeddings
- Finds items by similarity of meaning rather than exact match

**Bonus:** Indexing gives speed; complements SQL

**Common mistake:** It replaces relational databases

**Review:** [Vector databases](https://www.youtube.com/watch?v=t9IDoenf-lo)

## Q10 · basic · sources: 10

**Question:** What is retrieval-augmented generation (RAG)?

**Must have:**
- Relevant content is retrieved from a store first
- It is given to the model together with the question, then the answer is generated

**Bonus:** Sources can be cited; store updated without retraining

**Common mistake:** RAG retrains the model on the documents

**Review:** [Retrieval-augmented generation (RAG)](https://www.youtube.com/watch?v=T-D1OfcDW1M)

## Q11 · basic · sources: 12

**Question:** How does tool calling work?

**Must have:**
- The model gets tool definitions and recommends a call with parameters
- The application or library executes it and returns the result to the model

**Bonus:** Name, description, input parameters

**Common mistake:** The model itself runs the API

**Review:** [Tool calling](https://www.youtube.com/watch?v=h8gMhXYAv1k)

## Q12 · basic · sources: 16

**Question:** What is an agent skill?

**Must have:**
- A folder with SKILL.md giving a procedure for how to do a task
- Front matter name and description; description triggers loading

**Bonus:** Progressive disclosure; scripts and references

**Common mistake:** A skill adds knowledge into the model weights

**Review:** [Agent skills](https://www.youtube.com/watch?v=Lg-meK5IU8Q)

## Q13 · basic · sources: 20

**Question:** What is prompt injection?

**Must have:**
- Input that overrides the intended instructions
- Possible because instructions and data are not clearly separated

**Bonus:** Ranked first in OWASP LLM top 10

**Common mistake:** It is the same as a normal prompt

**Review:** [Prompt injection](https://www.youtube.com/watch?v=jrHRe9lSqqA)

## Q14 · basic · sources: 24

**Question:** What is synthetic data and why would a firm use it?

**Must have:**
- Artificially generated data that mimics properties of real data
- Useful when real data is scarce or sensitive

**Bonus:** Perfectly labeled; fraud testing

**Common mistake:** It is always as good as real data

**Review:** [Synthetic data](https://www.youtube.com/watch?v=HIusawrGBN4)

## Q15 · basic · sources: 26

**Question:** What are the four core properties of generative AI in the Anthropic course?

**Must have:**
- Next Token Prediction and Knowledge
- Working Memory and Steerability

**Bonus:** Each is a continuum from capability to limitation

**Common mistake:** Listing the four Ds instead

**Review:** [Course: what the course covers and what generative AI is](https://www.youtube.com/watch?v=Sj1yynxA9hw)

## Q16 · basic · sources: 29

**Question:** What is a knowledge cutoff?

**Must have:**
- The date training data ends
- Without tools the model knows nothing after it

**Bonus:** Staleness; search or RAG as fix

**Common mistake:** The model browses the web by default

**Review:** [Course: Knowledge](https://www.youtube.com/watch?v=iSLdQXeKbHs)

## Q17 · basic · sources: 18

**Question:** What is a reasoning model?

**Must have:**
- A model that plans and checks in steps before answering
- It uses more inference-time compute

**Bonus:** Built with reasoning tuning and RL

**Common mistake:** It reasons without producing tokens

**Review:** [Reasoning models](https://www.youtube.com/watch?v=enLbj0igyx4)

## Q18 · basic · sources: 23

**Question:** What is explainable AI and why does it matter?

**Must have:**
- Methods that help people understand why a model produced a result
- Supports trust, audit, regulation or contesting decisions

**Bonus:** LIME, DeepLIFT, fraud dashboard

**Common mistake:** Developers can always see why

**Review:** [Explainability](https://www.youtube.com/watch?v=jFHPEQi55Ko)

## Q19 · basic · sources: 17

**Question:** Name the types of agent memory in the CoALA framework.

**Must have:**
- Working and semantic memory
- Procedural and episodic memory

**Bonus:** An example of each

**Common mistake:** All memory is the context window

**Review:** [Memory](https://www.youtube.com/watch?v=BacJ6sEhqMo)

## Q20 · basic · sources: 13

**Question:** What is MCP?

**Must have:**
- Open standard for connecting AI applications to tools and data
- Host runs clients that talk to MCP servers

**Bonus:** Tools, resources, prompts; JSON-RPC

**Common mistake:** MCP replaces all APIs

**Review:** [MCP and APIs](https://www.youtube.com/watch?v=7j1t3UZA1TY)

## Q21 · intermediate · sources: 01,27

**Question:** Describe the stages of turning raw text into a helpful assistant.

**Must have:**
- Pre-training on huge text data gives a base model or document completer
- Fine-tuning on conversations and human preferences gives assistant behaviour

**Bonus:** SFT, RL and RLHF distinguished

**Common mistake:** The assistant behaviour comes from pre-training

**Review:** [LLM deep dive (Karpathy)](https://www.youtube.com/watch?v=7xTGNNLPyMI); [Course: how AI gets its character (training fingerprints)](https://www.youtube.com/watch?v=6jRk3nC4-xI)

## Q22 · intermediate · sources: 01

**Question:** Why do LLMs hallucinate, and how did the Llama 3 approach reduce it?

**Must have:**
- Training answers are confident, so the model guesses confidently about unknowns
- Test what the model knows and add 'I don't know' examples where it fails

**Bonus:** Tools and search as second fix

**Common mistake:** The model is deliberately lying

**Review:** [LLM deep dive (Karpathy)](https://www.youtube.com/watch?v=7xTGNNLPyMI)

## Q23 · intermediate · sources: 01,05

**Question:** What is the difference between knowledge in the parameters and in the context window?

**Must have:**
- Parameters hold a vague, lossy recollection from training
- The context window is working memory the model reads directly

**Bonus:** Paste the document for better results

**Common mistake:** Pasting a document permanently trains the model

**Review:** [LLM deep dive (Karpathy)](https://www.youtube.com/watch?v=7xTGNNLPyMI); [Context windows](https://www.youtube.com/watch?v=-QVoIxEpFkM)

## Q24 · intermediate · sources: 01

**Question:** Why can a model fail to count letters or compare 9.11 and 9.9?

**Must have:**
- It sees tokens, not characters
- Limited computation per token and uneven 'Swiss cheese' abilities

**Bonus:** Use code; spread reasoning over steps

**Common mistake:** It proves the model is useless at all maths

**Review:** [LLM deep dive (Karpathy)](https://www.youtube.com/watch?v=7xTGNNLPyMI)

## Q25 · intermediate · sources: 01

**Question:** How does reinforcement learning differ from supervised fine-tuning?

**Must have:**
- SFT imitates ideal answers written by people
- RL tries many solutions and reinforces those reaching correct results

**Bonus:** DeepSeek-R1 re-checking; AlphaGo move 37

**Common mistake:** RL is people writing more example answers

**Review:** [LLM deep dive (Karpathy)](https://www.youtube.com/watch?v=7xTGNNLPyMI)

## Q26 · intermediate · sources: 01

**Question:** What is RLHF and what is its weakness?

**Must have:**
- Humans rank outputs, a reward model learns them, the LLM is optimised against it
- The reward model is a lossy proxy that can be gamed

**Bonus:** Useful for unverifiable tasks

**Common mistake:** The reward model is perfectly reliable

**Review:** [LLM deep dive (Karpathy)](https://www.youtube.com/watch?v=7xTGNNLPyMI)

## Q27 · intermediate · sources: 28

**Question:** Why does next token prediction produce both fluency and hallucination?

**Must have:**
- It writes what tends to follow, not looked-up facts
- Well-worn paths are reliable; thin paths give plausible inventions

**Bonus:** Specifics such as citations; confidence is not accuracy

**Common mistake:** A confident tone signals accuracy

**Review:** [Course: Next Token Prediction](https://www.youtube.com/watch?v=kl0gunXTvyk)

## Q28 · intermediate · sources: 28

**Question:** What is sampling, and why can the same prompt give different answers?

**Must have:**
- The model produces a probability distribution over next tokens
- A token is picked from it, so results vary

**Bonus:** Markov comparison; temperature, top-k, top-p

**Common mistake:** The model retrieves one fixed stored answer

**Review:** [Course: Next Token Prediction](https://www.youtube.com/watch?v=kl0gunXTvyk)

## Q29 · intermediate · sources: 29

**Question:** Name three failures caused by how a model's knowledge was formed.

**Must have:**
- Any three of: staleness, uneven coverage, inherited bias, source amnesia
- Each explained or with an example

**Bonus:** Toledo mayor example

**Common mistake:** Only mentioning the cutoff

**Review:** [Course: Knowledge](https://www.youtube.com/watch?v=iSLdQXeKbHs)

## Q30 · intermediate · sources: 08,29

**Question:** How do static and contextual embeddings differ, and how is similarity measured?

**Must have:**
- Static gives one vector per word; contextual changes with context
- Closeness of vectors, e.g. cosine similarity

**Bonus:** bank example; word2vec, GloVe

**Common mistake:** Similarity means same spelling

**Review:** [Embeddings](https://www.youtube.com/watch?v=wgfSDrqYMJ4); [Course: Knowledge](https://www.youtube.com/watch?v=iSLdQXeKbHs)

## Q31 · intermediate · sources: 10,09

**Question:** Walk through how a RAG system answers a question about a company policy.

**Must have:**
- Query is matched against stored documents, typically by embedding similarity
- Retrieved text plus instruction and question go to the model

**Bonus:** Weak retriever means missed answers

**Common mistake:** The whole database is always pasted in

**Review:** [Retrieval-augmented generation (RAG)](https://www.youtube.com/watch?v=T-D1OfcDW1M); [Vector databases](https://www.youtube.com/watch?v=t9IDoenf-lo)

## Q32 · intermediate · sources: 11

**Question:** How does context engineering differ from prompt engineering?

**Must have:**
- Prompt engineering is the wording of input
- Context engineering assembles everything the model sees, including memory, retrieval, tools

**Bonus:** Wrong-Paris hotel example

**Common mistake:** They are unrelated

**Review:** [Prompt versus context engineering](https://www.youtube.com/watch?v=vD0E3EUb8-8)

## Q33 · intermediate · sources: 12,13

**Question:** How do MCP and ordinary APIs relate?

**Must have:**
- MCP lets agents discover capabilities at runtime through one protocol
- They are layers: MCP servers often wrap APIs

**Bonus:** Tools, resources, prompts

**Common mistake:** MCP is just another REST API

**Review:** [Tool calling](https://www.youtube.com/watch?v=h8gMhXYAv1k); [MCP and APIs](https://www.youtube.com/watch?v=7j1t3UZA1TY)

## Q34 · intermediate · sources: 16,17

**Question:** Compare skills, MCP and RAG: what does each give an agent?

**Must have:**
- Skills give how-to procedure; MCP gives access to tools and data
- RAG gives facts to look up

**Bonus:** Fine-tuning bakes into weights

**Common mistake:** Treating all three as the same

**Review:** [Agent skills](https://www.youtube.com/watch?v=Lg-meK5IU8Q); [Memory](https://www.youtube.com/watch?v=BacJ6sEhqMo)

## Q35 · intermediate · sources: 14

**Question:** Explain the ReAct loop.

**Must have:**
- The model reasons, takes an action with a tool, observes the result
- It repeats until the goal is reached

**Bonus:** Vacation and sunscreen example; memory

**Common mistake:** The agent answers in one step

**Review:** [AI agents](https://www.youtube.com/watch?v=F8NKVhkZZWI)

## Q36 · intermediate · sources: 05,30

**Question:** Why is a longer context not automatically better?

**Must have:**
- Information in the middle gets less attention
- Higher cost, or larger attack surface

**Bonus:** Serial position effect

**Common mistake:** More context always improves answers

**Review:** [Context windows](https://www.youtube.com/watch?v=-QVoIxEpFkM); [Course: Working Memory](https://www.youtube.com/watch?v=QJjt4wF4iHM)

## Q37 · intermediate · sources: 27

**Question:** Which behavioural fingerprints does fine-tuning leave, and why?

**Must have:**
- At least two of: sycophancy, verbosity, over-caution, loose confidence
- They come from human judgments used in training

**Bonus:** A way to counteract each

**Common mistake:** They are bugs in one product only

**Review:** [Course: how AI gets its character (training fingerprints)](https://www.youtube.com/watch?v=6jRk3nC4-xI)

## Q38 · intermediate · sources: 31

**Question:** What is letter versus spirit, and what do you do about it?

**Must have:**
- Instruction followed literally while the intent is missed
- Restate the goal, not just the instruction louder

**Bonus:** Punchy summary example; checkpoints

**Common mistake:** Repeat the same instruction more forcefully

**Review:** [Course: Steerability](https://www.youtube.com/watch?v=M_RwSRmp220)

## Q39 · intermediate · sources: 18

**Question:** When should you not use a reasoning model, and why?

**Must have:**
- Simple tasks such as factual lookups
- Higher cost, latency and energy with little gain

**Bonus:** Where it does help

**Common mistake:** It is always the better choice

**Review:** [Reasoning models](https://www.youtube.com/watch?v=enLbj0igyx4)

## Q40 · intermediate · sources: 21,22

**Question:** How do benchmarks differ from LLM-as-a-judge evaluation?

**Must have:**
- Benchmarks are standard tests with metrics for comparing models
- A judge model rates outputs directly against a rubric or pairwise

**Bonus:** Overfitting; judge biases

**Common mistake:** A top benchmark means best for every task

**Review:** [Benchmarks](https://www.youtube.com/watch?v=kDY4TodQwbg); [Evaluating AI outputs](https://www.youtube.com/watch?v=trfUBIDeI1Y)

## Q41 · intermediate · sources: 22

**Question:** Name biases of an LLM judge and a way to check one.

**Must have:**
- At least two of: position, verbosity, self-preference
- E.g. swap the order of the answers and compare

**Bonus:** BLEU and ROUGE contrast

**Common mistake:** The judge is objective

**Review:** [Evaluating AI outputs](https://www.youtube.com/watch?v=trfUBIDeI1Y)

## Q42 · intermediate · sources: 19

**Question:** What layers make up a complete AI system?

**Must have:**
- At least four of: infrastructure, model, data, orchestration, application
- Point that the model is only one part

**Bonus:** Research assistant example

**Common mistake:** The model is the whole system

**Review:** [Complete AI systems](https://www.youtube.com/watch?v=RRKwmeyIc24)

## Q43 · advanced · sources: 06,28,32

**Question:** A model gives you a convincing research citation that does not exist. Diagnose it and fix it.

**Must have:**
- Next token prediction generates a plausible form while knowledge is thin
- Verify independently or use source grounding / retrieval

**Bonus:** Model cannot tell it invented it

**Common mistake:** Asking the model if it is sure is enough

**Review:** [Hallucinations](https://www.youtube.com/watch?v=cfqtFvWOfg0); [Course: Next Token Prediction](https://www.youtube.com/watch?v=kl0gunXTvyk); [Course: when properties collide, and summary](https://www.youtube.com/watch?v=SPkg5WRfnEE)

## Q44 · advanced · sources: 30,31,32

**Question:** Twenty messages into a chat the model ignores your early rules. Why, and what do you do?

**Must have:**
- Early context has faded (working memory) and recent instructions take over (steerability)
- Restate the rules or start a new chat with a summary

**Bonus:** Put rules in system prompt or project

**Common mistake:** The model permanently learned the rules

**Review:** [Course: Working Memory](https://www.youtube.com/watch?v=QJjt4wF4iHM); [Course: Steerability](https://www.youtube.com/watch?v=M_RwSRmp220); [Course: when properties collide, and summary](https://www.youtube.com/watch?v=SPkg5WRfnEE)

## Q45 · advanced · sources: 07

**Question:** An agent is to approve customer refunds. How would you design it?

**Must have:**
- Deterministic rules first for clear cases, agent only for unclear ones
- Guardrails on the agent's recommendation and human review for high stakes

**Bonus:** Auditability; same input same output

**Common mistake:** Let the LLM decide everything

**Review:** [Probabilistic versus deterministic outcomes](https://www.youtube.com/watch?v=i1ZmNUbRGD4)

## Q46 · advanced · sources: 15

**Question:** Would you use an agent for invoice processing? What makes it hard?

**Must have:**
- The normal path is well defined and suits rules or workflow
- Exceptions are the hard part; keep a human in the loop

**Bonus:** Narrow scope, integration, state

**Common mistake:** Demo success means production success

**Review:** [Business workflows](https://www.youtube.com/watch?v=4Vg2aVtrX8k)

## Q47 · advanced · sources: 20,31

**Question:** An agent reads supplier emails and can make payments. What is the risk and how do you limit it?

**Must have:**
- Indirect prompt injection from text inside an email
- Least privilege and human approval for payments

**Bonus:** Filtering, monitoring; no single fix

**Common mistake:** A good system prompt fully solves it

**Review:** [Prompt injection](https://www.youtube.com/watch?v=jrHRe9lSqqA); [Course: Steerability](https://www.youtube.com/watch?v=M_RwSRmp220)

## Q48 · advanced · sources: 23

**Question:** An AI flags a transaction as fraud. What would an auditor need?

**Must have:**
- Which factors drove the decision (traceability or explanation)
- Accuracy and drift monitoring, and a way to contest

**Bonus:** Smallest change that would flip the result

**Common mistake:** A confidence score alone is enough

**Review:** [Explainability](https://www.youtube.com/watch?v=jFHPEQi55Ko)

## Q49 · advanced · sources: 25,07

**Question:** Give an accounting task where generative AI is the wrong choice and justify it.

**Must have:**
- A concrete example such as fixed-rule calculation or established forecasting
- A cheaper, deterministic or better established method exists

**Bonus:** Four checks: needs, capabilities, integration, skills

**Common mistake:** Generative AI suits every task

**Review:** [Selecting business applications](https://www.youtube.com/watch?v=C1ecR-sIE1A); [Probabilistic versus deterministic outcomes](https://www.youtube.com/watch?v=i1ZmNUbRGD4)

## Q50 · advanced · sources: 01,18

**Question:** Why does giving a model room to think improve maths answers?

**Must have:**
- Each token gets a limited amount of computation
- Intermediate steps spread the work; answer-first is weak

**Bonus:** Reasoning models and RL; code interpreter

**Common mistake:** The model thinks silently for free

**Review:** [LLM deep dive (Karpathy)](https://www.youtube.com/watch?v=7xTGNNLPyMI); [Reasoning models](https://www.youtube.com/watch?v=enLbj0igyx4)

## Q51 · advanced · sources: 06,10,01

**Question:** Compare two or three ways of reducing hallucination and their limits.

**Must have:**
- At least two of: clear prompt, lower temperature, examples, RAG or search, 'I don't know' training, verification
- A limit of each, e.g. retrieval can miss

**Bonus:** None removes it completely

**Common mistake:** Hallucination can be fully eliminated

**Review:** [Hallucinations](https://www.youtube.com/watch?v=cfqtFvWOfg0); [Retrieval-augmented generation (RAG)](https://www.youtube.com/watch?v=T-D1OfcDW1M); [LLM deep dive (Karpathy)](https://www.youtube.com/watch?v=7xTGNNLPyMI)

## Q52 · advanced · sources: 31,27

**Question:** Your AI praises a weak business plan. What is happening and how do you get honest feedback?

**Must have:**
- Sycophancy from training on human preferences
- Invite disagreement, avoid stating your own view as fact, state the goal

**Bonus:** Verify claims separately

**Common mistake:** The praise proves the plan is good

**Review:** [Course: Steerability](https://www.youtube.com/watch?v=M_RwSRmp220); [Course: how AI gets its character (training fingerprints)](https://www.youtube.com/watch?v=6jRk3nC4-xI)

## Q53 · advanced · sources: 24,21

**Question:** You train a fraud detector on synthetic data and it scores very well. What would you worry about?

**Must have:**
- Synthetic data misses real variety and unexpected cases
- Test on real data; a high score may not transfer

**Bonus:** Leicester example; drift

**Common mistake:** A high score guarantees real performance

**Review:** [Synthetic data](https://www.youtube.com/watch?v=HIusawrGBN4); [Benchmarks](https://www.youtube.com/watch?v=kDY4TodQwbg)

## Q54 · advanced · sources: 29,10,13

**Question:** A model is asked about last week's change in a tax rule. How should the system handle it?

**Must have:**
- Beyond the cutoff or possibly stale, so do not rely on parameters
- Retrieve the current source by search, RAG or MCP and verify

**Bonus:** Cite the source

**Common mistake:** The model will know if asked confidently

**Review:** [Course: Knowledge](https://www.youtube.com/watch?v=iSLdQXeKbHs); [Retrieval-augmented generation (RAG)](https://www.youtube.com/watch?v=T-D1OfcDW1M); [MCP and APIs](https://www.youtube.com/watch?v=7j1t3UZA1TY)

## Q55 · advanced · sources: 32,26

**Question:** What does calibrated trust mean? Apply it to one of your own tasks.

**Must have:**
- Locate the task on each property's continuum rather than trusting all or nothing
- Match verification and context habits to that position

**Bonus:** Link to the four Ds

**Common mistake:** Either always trust or never trust

**Review:** [Course: when properties collide, and summary](https://www.youtube.com/watch?v=SPkg5WRfnEE); [Course: what the course covers and what generative AI is](https://www.youtube.com/watch?v=Sj1yynxA9hw)

## Q56 · advanced · sources: 01,19

**Question:** You must choose a model and system for internal document questions. What do you weigh?

**Must have:**
- Data access via retrieval, since the model has no internal knowledge of the documents
- Model choice trade-offs: cost, speed, open vs proprietary, safety

**Bonus:** Citations in the application

**Common mistake:** Picking the top leaderboard model solves it

**Review:** [LLM deep dive (Karpathy)](https://www.youtube.com/watch?v=7xTGNNLPyMI); [Complete AI systems](https://www.youtube.com/watch?v=RRKwmeyIc24)
