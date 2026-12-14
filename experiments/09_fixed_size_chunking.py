import pymupdf
from pathlib import Path

file_path = Path("data/raw/swara_baby_drhp.pdf.pdf")
doc = pymupdf.open(file_path)

page_number = 50
page = doc[page_number-1]
text = page.get_text("text")
chunk_size = 100
chunks = []

for start in range(0,len(text),chunk_size):
    end = start + chunk_size
    chunk = text[start:end]
    chunks.append(chunk)

for i, chunk in enumerate(chunks):
    print(f"chunk{i+1}:{chunk}")
