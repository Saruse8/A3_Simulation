# Agent skills

Source: [What AI Agent Skills Are and How They Work](https://www.youtube.com/watch?v=Lg-meK5IU8Q)

- Skills give agents procedural knowledge: how a task is done, in what order, with what judgement.
- A skill is a folder with SKILL.md: YAML front matter (name and description are required; the description is the trigger) and Markdown instructions; optional scripts, references and assets.
- Progressive disclosure: (1) only names and descriptions at start, (2) full instructions when the task matches, (3) extra files when needed. This saves context.
- Compare: MCP = what the agent can reach; RAG = facts to look up; fine-tuning = knowledge baked into weights (costly); skills = how to do it.
- Open standard (agentskills.io). Skills can run code, so review them like any software dependency.
Be able to explain: progressive disclosure; skill vs MCP vs RAG.
