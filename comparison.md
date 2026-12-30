# Chunking Strategy Comparison

Evaluation using 10 test questions and top-3 vector search results.

| Strategy | Chunks | Average chunk size | Questions with results |
|---|---:|---:|---:|
| Fixed-size | 233 | 775 | 10/10 |
| Heading-based | 305 | 526 | 10/10 |

## Observations

- Fixed-size chunking creates chunks of approximately equal size.
- Heading-based chunking groups text using heading patterns.
- Both strategies returned search results for all 10 questions.
- Search results must be manually checked for relevance before claiming a true hit rate.

## Conclusion

Both chunking strategies support document retrieval. Heading-based chunking produced smaller average chunks, while fixed-size chunking produced larger chunks.