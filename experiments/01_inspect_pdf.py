import fitz
from pathlib import Path

pdf_path = Path("data/raw/swara_baby_drhp.pdf.pdf")

doc = fitz.open(pdf_path)
print("Total_pages : ",len(doc))
total_characters = 0
pages_with_text = 0
pages_without_text = 0


for pn, p in enumerate(doc):
    text = p.get_text()

    if text.strip():
        pages_with_text += 1
    else:
        pages_without_text += 1

    total_characters += len(text)

print("pages containing text:",pages_with_text)
print("pages without text:",pages_without_text)
print("total extracted character: ",total_characters)

selected_pages = [0,4,329]

for pn in selected_pages:
    page = doc[pn]

    text = page.get_text()

    print("\n"+"="*60)
    print("PDF PAGE:",pn+1)
    print("="*60)
    print(text[:1000])

doc.close()
