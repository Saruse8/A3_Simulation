# Reasoning models

Source: [What Are Large Reasoning Models (LRMs)? Smarter AI Beyond LLMs](https://www.youtube.com/watch?v=enLbj0igyx4)

- A large reasoning model (LRM) plans, weighs options and checks before answering; it still outputs tokens.
- Built from a pre-trained LLM, then reasoning tuning on problems with worked chains of thought, reinforcement learning (human feedback or process reward models scoring steps) and sometimes distillation from a larger teacher.
- Inference-time (test-time) compute: more thinking for harder tasks (several chains, voting, backtracking, tool checks).
- Trade-off: better multi-step reasoning, less need for prompt tricks; higher cost, latency and energy. Simple tasks do not need it.
Be able to explain: when not to use a reasoning model.
