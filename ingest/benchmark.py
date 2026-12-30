
import json
from sentence_transformers import CrossEncoder
from ingest.hybrid_search import hybrid_search, model, client

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

with open("data/multilingual_test_queries.json", "r", encoding="utf-8") as file:
    queries = json.load(file)

report = [
    "# Day 9 Retrieval Benchmark",
    "",
    "| Query | Language | Dense result | Hybrid result | Reranked result |",
    "|---|---|---|---|---|"
]

for item in queries:
    question = item["query"]

    language = (
        "Tamil"
        if any("\u0B80" <= c <= "\u0BFF" for c in question)
        else "English"
    )

    embedding = model.encode(question).tolist()

    dense = client.query_points(
        collection_name="manuals_heading",
        query=embedding,
        limit=5
    ).points

    hybrid = hybrid_search(question)

    pairs = [(question, result["text"]) for result in hybrid]
    scores = reranker.predict(pairs)

    reranked = sorted(
        zip(hybrid, scores),
        key=lambda x: x[1],
        reverse=True
    )

    dense_result = (
        f'{dense[0].payload.get("source", "")}, Page {dense[0].payload.get("page", "")}'
        if dense else "None"
    )

    hybrid_result = (
        f'{hybrid[0]["source"]}, Page {hybrid[0]["page"]}'
        if hybrid else "None"
    )

    rerank_result = (
        f'{reranked[0][0]["source"]}, Page {reranked[0][0]["page"]}'
        if reranked else "None"
    )

    report.append(
        f"| {question} | {language} | {dense_result} | "
        f"{hybrid_result} | {rerank_result} |"
    )

report.extend([
    "",
    "## Notes",
    "",
    "- Dense search uses Sentence Transformers.",
    "- Hybrid search combines BM25 and dense search using RRF.",
    "- Cross-encoder reranking reorders hybrid results.",
    "- Results show retrieved pages, not verified relevance.",
    "- Current embedding and reranking models are English-focused, "
    "so Tamil retrieval may be less accurate."
])

with open("benchmark.md", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

client.close()

print("Benchmark completed!")
print("Report saved as benchmark.md")
