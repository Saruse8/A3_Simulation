# Context windows

Source: [What is a Context Window? Unlocking LLM Secrets](https://www.youtube.com/watch?v=-QVoIxEpFkM)

- The context window is the model's working memory, measured in tokens (a token may be a character, part of a word or a word).
- It holds the system prompt, conversation history (user and model), attached documents and code, and retrieved (RAG) content.
- When a conversation exceeds it, early parts are lost and the model guesses, which can cause hallucinations.
- Longer windows cost more (compute grows roughly quadratically with length), can reduce quality (information in the middle of long inputs is used worst) and widen the attack surface for jailbreaks.
Be able to explain: why bigger is not always better.
