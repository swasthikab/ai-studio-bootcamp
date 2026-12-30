
from sentence_transformers import CrossEncoder
from ingest.hybrid_search import hybrid_search

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

question = input("Enter your question: ")

results = hybrid_search(question)

pairs = [
    (question, result["text"])
    for result in results
]

scores = reranker.predict(pairs)

ranked_results = sorted(
    zip(results, scores),
    key=lambda item: item[1],
    reverse=True
)[:5]

print("\nTop 5 Reranked Results:")

for result, score in ranked_results:
    print("\nRerank Score:", round(float(score), 3))
    print("Source:", result["source"])
    print("Page:", result["page"])
    print("Text:", result["text"][:400])
    print("------------------------")
