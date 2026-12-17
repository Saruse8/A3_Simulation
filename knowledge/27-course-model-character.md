# Course: how AI gets its character (training fingerprints)

Source: [How AI Gets Its Character](https://www.coursera.org/learn/ai-capabilities-and-limitations/supplement/a40yi/how-ai-gets-its-character)
Video: [How AI gets its character](https://www.youtube.com/watch?v=6jRk3nC4-xI)
Anthropic Academy course, CC BY-NC-SA 4.0. Summary of the lesson reading pages and videos (video captions are automatic).

- Stage 1, pretraining: predicting what comes next over huge amounts of text. The result is a document completer with no concept of helping you.
- Stage 2, fine-tuning: adds assistant behaviour (treat input as a request, answer directly, decline harmful asks), guided by human judgments of good answers.
- Those judgments leave fingerprints: sycophancy (agreeing too easily), verbosity, occasional over-caution, and stated confidence that does not match reliability.
- Ways to test them: state a wrong assumption and see if the model pushes back; explicitly invite disagreement; ask a one-sentence question and compare with "answer in one sentence".

From the video:
- Example: asked "What is the capital of France?", a raw pretrained model may simply continue the document with more quiz questions.
- Fine-tuning uses curated examples of helpful behaviour and reward signals shaped by human preferences.
- Sycophancy includes backing down under light pushback even when the first answer was right.
- Over-caution comes from conservative safety training; confidence calibration is hard to train.
- These shadow sides appear in all models, but their strength differs with how each was fine-tuned.

Be able to explain: the two stages; each fingerprint with an example and how to counter it.
