
import json
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

model = SentenceTransformer("all-MiniLM-L6-v2")

client = QdrantClient(path="qdrant_storage")

with open("data/test_queries.json", "r", encoding="utf-8") as file:
    test_queries = json.load(file)

hits = 0

for test in test_queries:
    question = test["query"]
    expected_id = test["expected_id"]

    query_embedding = model.encode(question).tolist()

    results = client.query_points(
        collection_name="carevoice_faqs",
        query=query_embedding,
        limit=3
    ).points

    result_ids = [result.id for result in results]

    if expected_id in result_ids:
        hits += 1
        status = "HIT"
    else:
        status = "MISS"

    print("\nQuestion:", question)
    print("Expected FAQ ID:", expected_id)
    print("Top 3 FAQ IDs:", result_ids)
    print("Result:", status)
    print("--------------------------")

hit_rate = (hits / len(test_queries)) * 100

print("\n========== FINAL RESULTS ==========")
print("Total test questions:", len(test_queries))
print("Successful hits:", hits)
print("Hit-rate@3:", round(hit_rate, 2), "%")

client.close()
