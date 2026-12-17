# Course: Working Memory

Source: [Working Memory](https://www.coursera.org/learn/ai-capabilities-and-limitations/supplement/fA8L2/working-memory)
Video: [Context window](https://www.youtube.com/watch?v=QJjt4wF4iHM)
Anthropic Academy course, CC BY-NC-SA 4.0. Summary of the lesson reading pages and videos (video captions are automatic).

- The model attends only to what is inside its fixed-size context window.
- Capability zone: material fits comfortably, the session is current, relevant context is supplied.
- Limitation zone: very long documents or chats, expecting memory across sessions, key information buried in the middle of long input.
- This property behaves like a cliff rather than a gradual slope; silent truncation can happen without warning.
- The model does not learn from your corrections; it only responds to what is currently in context.
- Good practice: put important material first, split long work into chunks, supply critical context again.
- Product features: memory, compaction, projects/workspaces, larger windows, multi-agent workflows.
- Link to 4D: Description (how to structure context).

From the video:
- Instructions, earlier replies, uploaded files and the conversation all share one finite window.
- When it overflows, usually the oldest material drops, often silently. A new chat starts empty unless memory or a file such as CLAUDE.md carries something over.
- The window is limited because the whole context is processed for every reply.
- Lost in the middle: material buried in the middle of long input tends to weigh less than the start or end.
- Features: memory, compaction, projects, skills (instructions loaded only when needed), multi-agent workflows with separate windows.
- If a long chat gets worse, start a new one with a short summary.

From the exercise ([page](https://academy.claude.com/courses/ai-capabilities-and-limitations/try-it-out-q7hdjm9twcbt)):
- Serial position effect: beginnings (primacy) and ends (recency) are remembered best; models show a similar U shape.
- The page cites 2023 Stanford research with accuracy dropping by more than 30% for a fact buried in the middle.
- State key instructions early and repeat them near the end; more context is not automatically better.

Be able to explain: what a context window is; the cliff idea; lost-in-the-middle; how to work around it.
