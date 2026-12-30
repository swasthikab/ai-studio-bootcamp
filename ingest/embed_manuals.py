
import json
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

model = SentenceTransformer("all-MiniLM-L6-v2")

with open("data/fixed_chunks.json", "r", encoding="utf-8") as file:
    fixed_chunks = json.load(file)

with open("data/heading_chunks.json", "r", encoding="utf-8") as file:
    heading_chunks = json.load(file)

client = QdrantClient(path="qdrant_storage")

def store_chunks(chunks, collection_name):
    embeddings = model.encode([chunk["text"] for chunk in chunks])

    if client.collection_exists(collection_name):
        client.delete_collection(collection_name)

    client.create_collection(
        collection_name=collection_name,
        vectors_config=VectorParams(
            size=384,
            distance=Distance.COSINE
        )
    )

    points = []

    for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
        points.append(
            PointStruct(
                id=i,
                vector=embedding.tolist(),
                payload=chunk
            )
        )

    client.upsert(
        collection_name=collection_name,
        points=points
    )

    print(collection_name, "stored:", len(points), "chunks")

store_chunks(fixed_chunks, "manuals_fixed")
store_chunks(heading_chunks, "manuals_heading")

client.close()

print("Both manual collections embedded and stored successfully!")
