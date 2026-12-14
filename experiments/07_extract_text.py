import pymupdf
from pathlib import Path

pdf_path = Path("data/raw/swara_baby_drhp.pdf.pdf")

doc = pymupdf.open(pdf_path)

page_number = 10
page = doc[page_number-1]
text = page.get_text("text")

print("page number:",page_number)
print("\nExtracted Text\n")
print(text)

print("\n total charcter: ",len(text))

doc.close()