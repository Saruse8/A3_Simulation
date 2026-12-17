# Tool calling

Source: [What is Tool Calling? Connecting LLMs to Your Data](https://www.youtube.com/watch?v=h8gMhXYAv1k)

- Tool calling connects an LLM to live data and actions (APIs, databases, code).
- The application sends messages plus tool definitions (name, description, input parameters). The model recommends a call; the application runs it and returns the result; the model writes the answer or asks for another call.
- Embedded tool calling: a library between the application and the model holds the definitions, runs the calls and handles retries, reducing wrong or invented calls.
Be able to explain: who actually executes the tool (the application or library, not the model).
Note (not from the video): the video says embedded calling stops hallucinations; more accurately it reduces tool-call errors, the answer can still be wrong.
