# Transformers

Source: [What are Transformers (Machine Learning Model)?](https://www.youtube.com/watch?v=ZXiruGOCn9s)

- A transformer turns one sequence into another (translation, summaries, writing).
- It has an encoder (processes the input) and a decoder (produces the output).
- The attention mechanism weighs which parts of the input are relevant to each other, giving context to each word.
- Unlike recurrent networks (RNNs), it need not process tokens one after another, so training can be parallelised and is much faster.
- Pre-trained on large unlabeled data, then fine-tuned with supervision (semi-supervised).
Be able to explain: what attention does; why transformers beat RNNs.
Note (not from the video): many modern LLMs such as the GPT family use only the decoder part.
