
import json
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct

model = SentenceTransformer("all-MiniLM-L6-v2")

with open("data/faqs.json", "r", encoding="utf-8") as file:
    faqs = json.load(file)

questions = [faq["question"] for faq in faqs]

embeddings = model.encode(questions)

client = QdrantClient(path="qdrant_storage")

collection_name = "carevoice_faqs"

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

for faq, embedding in zip(faqs, embeddings):
    points.append(
        PointStruct(
            id=faq["id"],
            vector=embedding.tolist(),
            payload={
                "question": faq["question"],
                "answer": faq["answer"]
            }
        )
    )

client.upsert(
    collection_name=collection_name,
    points=points
)

print("All FAQs embedded and stored successfully!")
print("Total FAQs:", len(faqs))
print("Stored in Qdrant:", collection_name)

client.close()
