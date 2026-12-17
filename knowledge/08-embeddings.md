# Embeddings

Source: [What are Word Embeddings?](https://www.youtube.com/watch?v=wgfSDrqYMJ4)

- Word embeddings represent words as numeric vectors; similar meanings lie close together.
- Learned from large text corpora by predicting words from their context; real vectors have hundreds of dimensions.
- Frequency-based (TF-IDF: frequent in one document, rare overall) vs prediction-based (word2vec with CBOW and skip-gram; GloVe uses global co-occurrence).
- Static embeddings give one vector per word; contextual embeddings in transformers change with context ("bank" of a river vs a money bank).
- Uses: classification, named entity recognition, similarity, question answering.
Be able to explain: static vs contextual embeddings.
