
import json
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

with open("data/heading_chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)

tokenized_chunks = [
    chunk["text"].lower().split()
    for chunk in chunks
]

bm25 = BM25Okapi(tokenized_chunks)

model = SentenceTransformer("all-MiniLM-L6-v2")
client = QdrantClient(path="qdrant_storage")


def get_key(chunk):
    return (
        chunk.get("source", ""),
        chunk.get("page", 0),
        chunk.get("text", "")
    )


def hybrid_search(question):
    tokens = question.lower().split()

    bm25_scores = bm25.get_scores(tokens)
    bm25_ranked = bm25_scores.argsort()[::-1][:20]

    combined = {}

    for rank, index in enumerate(bm25_ranked, start=1):
        chunk = chunks[index]
        key = get_key(chunk)

        combined[key] = {
            "chunk": chunk,
            "score": 1 / (60 + rank)
        }

    query_embedding = model.encode(question).tolist()

    dense_results = client.query_points(
        collection_name="manuals_heading",
        query=query_embedding,
        limit=20
    ).points

    for rank, result in enumerate(dense_results, start=1):
        chunk = result.payload
        key = get_key(chunk)

        if key not in combined:
            combined[key] = {
                "chunk": chunk,
                "score": 0
            }

        combined[key]["score"] += 1 / (60 + rank)

    ranked = sorted(
        combined.values(),
        key=lambda item: item["score"],
        reverse=True
    )[:20]

    results = []

    for item in ranked:
        chunk = item["chunk"].copy()
        chunk["rrf_score"] = item["score"]
        results.append(chunk)

    return results
