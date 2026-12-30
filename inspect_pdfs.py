import pymupdf
import os

folder = "data/manuals"

for filename in os.listdir(folder):
    if filename.endswith(".pdf"):
        path = os.path.join(folder, filename)

        doc = pymupdf.open(path)

        print("\nPDF:", filename)
        print("Pages:", len(doc))

        page = doc[0]
        text = page.get_text()

        print("First page characters:", len(text))
        print("Preview:", text[:200])

        doc.close()