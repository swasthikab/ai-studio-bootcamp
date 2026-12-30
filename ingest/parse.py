import pymupdf
import os

def parse_pdfs(folder="data/manuals"):
    documents = []

    for filename in os.listdir(folder):
        if filename.endswith(".pdf"):
            path = os.path.join(folder, filename)
            doc = pymupdf.open(path)

            for page_number, page in enumerate(doc):
                text = page.get_text()

                if text.strip():
                    documents.append({
                        "text": text,
                        "source": filename,
                        "page": page_number + 1
                    })

            doc.close()

    return documents


if __name__ == "__main__":
    documents = parse_pdfs()

    print("Total pages with extracted text:", len(documents))

    for item in documents[:3]:
        print("\nSource:", item["source"])
        print("Page:", item["page"])
        print("Text:", item["text"][:200])