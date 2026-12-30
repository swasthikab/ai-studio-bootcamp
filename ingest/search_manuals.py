
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient

model = SentenceTransformer("all-MiniLM-L6-v2")
client = QdrantClient(path="qdrant_storage")

collections = ["manuals_fixed", "manuals_heading"]

question = input("Enter your question: ")

query_embedding = model.encode(question).tolist()

for collection in collections:
    results = client.query_points(
        collection_name=collection,
        query=query_embedding,
        limit=3
    ).points

    print("\n==========", collection, "==========")

    for result in results:
        print("\nScore:", round(result.score, 3))
        print("Source:", result.payload["source"])
        print("Page:", result.payload["page"])
        print("Text:", result.payload["text"][:400])
        print("--------------------------")

client.close()
