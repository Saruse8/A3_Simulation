# Prompt injection

Source: [What Is a Prompt Injection Attack?](https://www.youtube.com/watch?v=jrHRe9lSqqA)

- Prompt injection: input that overrides the system's intended instructions (the car chatbot agreeing to sell an SUV for one dollar). Ranked first in OWASP's top 10 for LLM applications.
- Root cause: instructions and data are not clearly separated in an LLM.
- Direct: the user types the malicious instructions; jailbreaks (e.g. role play, "DAN") bypass guardrails. Indirect: instructions hidden in web pages, documents or other data the system reads.
- Consequences: malware generation, misinformation, data leaks, takeover.
- Defences (no single fix): curate training data, least privilege, human approval of important actions, input filtering, human feedback, model scanning and monitoring.
Be able to explain: direct vs indirect with an example.
