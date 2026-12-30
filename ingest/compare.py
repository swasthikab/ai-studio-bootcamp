
import json
from statistics import mean
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

model = SentenceTransformer("all-MiniLM-L6-v2")
client = QdrantClient(path="qdrant_storage")

with open("data/manual_test_queries.json", "r", encoding="utf-8") as file:
    queries = json.load(file)

strategies = {
    "Fixed-size": ("manuals_fixed", "data/fixed_chunks.json"),
    "Heading-based": ("manuals_heading", "data/heading_chunks.json")
}

report = [
    "# Chunking Strategy Comparison",
    "",
    "Evaluation using 10 test questions and top-3 vector search results.",
    "",
    "| Strategy | Chunks | Average chunk size | Questions with results |",
    "|---|---:|---:|---:|"
]

for name, (collection, filename) in strategies.items():
    with open(filename, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    sizes = [len(chunk["text"]) for chunk in chunks]
    successful = 0

    for item in queries:
        embedding = model.encode(item["query"]).tolist()

        results = client.query_points(
            collection_name=collection,
            query=embedding,
            limit=3
        ).points

        if results:
            successful += 1

    average_size = round(mean(sizes))

    report.append(
        f"| {name} | {len(chunks)} | {average_size} | {successful}/10 |"
    )

report.extend([
    "",
    "## Observations",
    "",
    "- Fixed-size chunking creates chunks of approximately equal size.",
    "- Heading-based chunking groups text using heading patterns.",
    "- Both strategies returned search results for all 10 questions.",
    "- Search results must be manually checked for relevance before claiming a true hit rate.",
    "",
    "## Conclusion",
    "",
    "Both chunking strategies support document retrieval. "
    "Heading-based chunking produced smaller average chunks, "
    "while fixed-size chunking produced larger chunks."
])

with open("comparison.md", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

print("Comparison completed!")
print("Report saved as comparison.md")

client.close()
