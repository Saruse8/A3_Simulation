# Course: when properties collide, and summary

Source: [When Properties Collide](https://www.coursera.org/learn/ai-capabilities-and-limitations/supplement/1rFbn/when-properties-collide)
Source: [Next Steps](https://www.coursera.org/learn/ai-capabilities-and-limitations/supplement/tvirg/next-steps)
Video: [Diagnosing AI failures](https://www.youtube.com/watch?v=SPkg5WRfnEE)
Video: [Applying the 4D Framework](https://www.youtube.com/watch?v=F7ciHDKAlCA)
Anthropic Academy course, CC BY-NC-SA 4.0. Summary of the lesson reading pages and videos (video captions are automatic).

- Most real failures involve two or more properties.
- Next Token Prediction + Knowledge: hallucinated specifics such as fake citations. Fix: verify them.
- Working Memory + Steerability: drift in long conversations. Fix: supply the context again.
- Other patterns named: confidently wrong maths (offload to code execution) and agreeing with a bad premise (invite pushback). Neither the page nor the video says which property pair causes these two.
- Method: name which properties are at play, then pick the fix that targets the limiting one. This is Discernment in practice.
- Calibrated trust: match verification and context habits to where the task sits on each continuum.

From the video:
- Citation example: the model produces a plausible reference where its knowledge has a gap, and cannot tell. Fix: verify, or use source grounding so real documents are retrieved.
- Drift example: constraints given early are ignored 20 messages later, because early context has faded and recent instructions take over. Fix: restate them or start a new chat.
- Diagnose before fixing the prompt: a knowledge problem and a working-memory problem can look alike but need different fixes.
- Repeated failures on one task type are a signal to restructure it, split it or keep it (Delegation).
- Four Ds are what you do; the four properties are what you respond to. Calibrated trust is a habit, not an attitude.

Be able to explain: diagnose a given failure by property pair and propose a targeted fix.
