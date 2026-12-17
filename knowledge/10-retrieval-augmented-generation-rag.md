# Retrieval-augmented generation (RAG)

Source: [What is Retrieval-Augmented Generation (RAG)?](https://www.youtube.com/watch?v=T-D1OfcDW1M)

- LLM problems RAG addresses: answers without a source and outdated knowledge.
- RAG: first retrieve relevant content from a store (documents, policies, web), then give the model instruction + retrieved content + question, and generate.
- Benefits: update the store instead of retraining; answers can cite evidence; less hallucination and data leakage; the model can say "I don't know".
- Weakness: a poor retriever means answerable questions go unanswered; both retriever and generator matter.
Be able to explain: the three parts of a RAG prompt.
