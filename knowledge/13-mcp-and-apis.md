# MCP and APIs

Source: [MCP vs API: Simplifying AI Agent Integration with External Data](https://www.youtube.com/watch?v=7j1t3UZA1TY)

- API: general rules for one system to use another's data or functions; REST uses HTTP methods (GET, POST, PUT, DELETE).
- MCP (Model Context Protocol, Anthropic, late 2024): open standard for connecting AI applications to tools and data, "USB-C for AI".
- Architecture: an MCP host runs clients that talk to MCP servers over JSON-RPC 2.0.
- Server primitives: tools (actions), resources (read-only data), prompt templates.
- Differences: MCP is built for LLM agents, lets them discover capabilities at runtime, and every server uses the same protocol; REST APIs each differ and need their own adapter.
- They are layers, not rivals: many MCP servers wrap existing APIs.
Be able to explain: dynamic discovery; the three primitives.
