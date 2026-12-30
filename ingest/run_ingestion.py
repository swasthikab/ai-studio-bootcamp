import json
from ingest.parse import parse_pdfs
from ingest.chunk import fixed_size_chunks, heading_based_chunks

documents = parse_pdfs()

fixed_chunks = fixed_size_chunks(documents)
heading_chunks = heading_based_chunks(documents)

with open("data/fixed_chunks.json", "w", encoding="utf-8") as f:
    json.dump(fixed_chunks, f, indent=4)

with open("data/heading_chunks.json", "w", encoding="utf-8") as f:
    json.dump(heading_chunks, f, indent=4)

print("Fixed-size chunks saved:", len(fixed_chunks))
print("Heading-based chunks saved:", len(heading_chunks))
print("Ingestion completed!")