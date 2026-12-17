# Course: Next Token Prediction

Source: [Next Token Prediction](https://www.coursera.org/learn/ai-capabilities-and-limitations/supplement/sywWv/next-token-prediction)
Video: [Next token prediction](https://www.youtube.com/watch?v=kl0gunXTvyk)
Anthropic Academy course, CC BY-NC-SA 4.0. Summary of the lesson reading pages and videos (video captions are automatic).

- The model writes by predicting what tends to follow what, closer to a very advanced autocomplete than to a search engine. This gives both fluency and hallucination.
- Capability zone: well-worn patterns such as summarising, reformatting, explaining common concepts.
- Limitation zone: novel or sparse territory, and tasks where "true" must be told apart from "sounds true".
- Fabrication concentrates in specifics: names, dates, statistics, citations, URLs, quotes. The more precise a claim, the more it needs checking.
- Because output is sampled, the same request can give different answers in fresh conversations.
- Mitigations: citations, uncertainty signalling, constrained generation, generator-verifier loops.
- Link to 4D: Discernment, because knowing the text was generated tells you what to scrutinise.

From the video:
- Demo: summarising a well-known essay goes well; listing three papers by a mid-level researcher in a niche subfield gives equally confident text that may be invented.
- A fake citation can satisfy the pattern as well as a real one.
- Confidence and smoothness are independent of accuracy. Treat output as a draft when stakes are high or the field is unfamiliar.
- A generator-verifier loop checks output against an outside source; constrained generation and skills narrow the room for fabrication.
- The model cannot reliably tell grounded from invented text, so the user has to check.
- Link to 4D: Discernment and Delegation.

From the exercise ([page](https://academy.claude.com/courses/ai-capabilities-and-limitations/try-it-out)):
- A Markov chain predicts the next word from a frequency table; normalising a row gives a probability distribution, and picking from it is sampling.
- LLMs sample the same way, but read the whole conversation and compute the distribution with a neural network, which is far less explainable.
- Sampling settings include temperature, top-k and top-p.

Be able to explain: why one mechanism produces both fluency and hallucination; which tasks are risky; how to mitigate.
