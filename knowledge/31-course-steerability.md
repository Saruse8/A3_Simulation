# Course: Steerability

Source: [Steerability](https://www.coursera.org/learn/ai-capabilities-and-limitations/supplement/RF2HH/steerability)
Video: [Steerability](https://www.youtube.com/watch?v=M_RwSRmp220)
Anthropic Academy course, CC BY-NC-SA 4.0. Summary of the lesson reading pages and videos (video captions are automatic).

- Fine-tuning taught the model to follow instructions, but it follows them by continuing a pattern, not by understanding intent.
- Capability zone: short, concrete, verifiable instructions (format, length, role).
- Limitation zone: long chains of reasoning, abstract or ambiguous requests, native numerical or logical precision.
- Failures: reasoning drift (small early errors compound) and letter over spirit (instruction met, intent missed).
- If the result is literal but useless, restate the goal; repeating the instruction more forcefully does not help.
- Mitigations: system prompts, code execution, visible reasoning, structured outputs, checkpoints between steps.

From the video:
- Example: "Summarize in under 100 words and make it punchy" was followed exactly, but the one important qualified finding was cut.
- Test question: how much room is there between what I typed and what I want?
- Strengths: format and style control, holding a persona, multi-step tasks, iterative refinement.
- Instructions hidden in a document or web page may be followed: prompt injection.
- State the goal ("persuade a sceptical audience"), add checkpoints in long chains, keep concrete instructions close to the task.
- Long reasoning or exact numbers need tighter human checks or a different tool.

4D links ([page](https://academy.claude.com/courses/ai-capabilities-and-limitations/steerability)):
- The sources link steerability to both Description (lesson page, video) and Delegation (videos).

Be able to explain: why steerability works and where it breaks; drift vs letter-over-spirit; format vs goal.
