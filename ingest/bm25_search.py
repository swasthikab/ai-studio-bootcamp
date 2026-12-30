
import json
from rank_bm25 import BM25Okapi

with open("data/heading_chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)

tokenized_chunks = [
    chunk["text"].lower().split()
    for chunk in chunks
]

bm25 = BM25Okapi(tokenized_chunks)

query = input("Enter your question: ")

tokenized_query = query.lower().split()

scores = bm25.get_scores(tokenized_query)

top_indices = scores.argsort()[-3:][::-1]

print("\nTop 3 BM25 Results:")

for index in top_indices:
    chunk = chunks[index]

    print("\nScore:", round(scores[index], 3))
    print("Source:", chunk["source"])
    print("Page:", chunk["page"])
    print("Text:", chunk["text"][:400])
    print("------------------------")
