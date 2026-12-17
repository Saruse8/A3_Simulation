# Probabilistic versus deterministic outcomes

Source: [AI Agents vs Business Rules: Which Should Make Decisions?](https://www.youtube.com/watch?v=i1ZmNUbRGD4)

- Business rules run in a rules engine: explicit if/then logic written by a person. Deterministic: same input, same output; easy to test and audit; cheap, no model call.
- AI agents receive a goal, context and tools and work out the steps. Built on LLMs, they are probabilistic: the same request can get different decisions.
- Use rules for well-defined decisions on structured data (eligibility, pricing tiers, regulated processes). Use agents for unstructured, unanticipated cases that need judgement.
- Hybrid design: rules first; unclear cases escalate to the agent; its recommendation passes deterministic guardrails; high-stakes cases go to a human in the loop.
Be able to explain: the refund example and why rules come first. Accounting link: auditability.
