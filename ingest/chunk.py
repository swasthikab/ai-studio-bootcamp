

def fixed_size_chunks(documents, chunk_size=1000, overlap=150):
    chunks = []

    for document in documents:
        text = document["text"]
        start = 0

        while start < len(text):
            end = min(start + chunk_size, len(text))
            chunk_text = text[start:end]

            if len(chunk_text.strip()) >= 100:
                chunks.append({
                    "text": chunk_text,
                    "source": document["source"],
                    "page": document["page"],
                    "strategy": "fixed"
                })

            start += chunk_size - overlap

    return chunks



import re

def heading_based_chunks(documents):
    chunks = []

    for document in documents:
        text = document["text"]

        sections = re.split(
            r'\n(?=\s*(?:\d+(?:\.\d+)*\.?\s+[A-Z]|[A-Z][A-Z\s]{5,})\s*:?)',
            text
        )

        current_section = ""

        for section in sections:
            section = section.strip()

            if not section:
                continue

            current_section += "\n" + section

            if len(current_section) >= 500:
                chunks.append({
                    "text": current_section,
                    "source": document["source"],
                    "page": document["page"],
                    "strategy": "heading"
                })
                current_section = ""

        if len(current_section.strip()) >= 100:
            chunks.append({
                "text": current_section,
                "source": document["source"],
                "page": document["page"],
                "strategy": "heading"
            })

    return chunks
