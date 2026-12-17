# Course: Knowledge

Source: [Knowledge](https://www.coursera.org/learn/ai-capabilities-and-limitations/supplement/kJU1l/knowledge)
Video: [Knowledge gaps](https://www.youtube.com/watch?v=iSLdQXeKbHs)
Anthropic Academy course, CC BY-NC-SA 4.0. Summary of the lesson reading pages and videos (video captions are automatic).

- Knowledge comes only from training data and is frozen at the knowledge cutoff. Without tools there is nothing after that date.
- The useful question is how well a topic was represented in training, not just whether the model "knows" it.
- Capability zone: frequent, consistent, reasonably recent topics. Limitation zone: rare, post-cutoff, niche, local or contested ones.
- Typical failures: staleness, uneven coverage, inherited bias in what counts as "normal", and source amnesia (cannot say where it learned something).
- Mitigations: web search, retrieval (RAG, MCP), tool use.
- Link to 4D: Delegation, i.e. when to hand over, when to supply context yourself, when to go elsewhere.

From the video:
- Demo: photosynthesis (common, stable) is answered well; "Who is the current mayor of Toledo?" may return a former office holder.
- Strengths: very broad knowledge and links between fields; related concepts sit close together as embeddings.
- Weak spots also include minority languages and recent developments.
- Bias example: assumptions about what a doctor or a family looks like.
- Features: web search, MCP connections to documents such as a company wiki, tools, and stating the cutoff date.
- Advice: verify time-sensitive facts; test before trusting in a new field, since skill in one area does not carry over.

From the exercise ([page](https://academy.claude.com/courses/ai-capabilities-and-limitations/try-it-out-31vzkl2dgi907)):
- Keyword search matches strings; embeddings place texts with similar meaning close together.
- A query is embedded too and the k nearest documents are retrieved. Real models use about a thousand dimensions that have no human names.
- Similarity is usually measured by cosine similarity (direction of the vectors).

Be able to explain: the knowledge cutoff; the four failures with an example each; how retrieval helps.
