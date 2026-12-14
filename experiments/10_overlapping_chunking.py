import pymupdf
from pathlib import Path

file_path = Path("data/raw/swara_baby_drhp.pdf.pdf")
doc = pymupdf.open(file_path)

page_number = 50
page = doc[page_number-1]

text = page.get_text("text")
chunk_size = 500
overlap = 50
chunks = []
step_size = chunk_size - overlap
for i in range(0,len(text),step_size):
    end = i+chunk_size
    chunk = text[i:end]
    chunks.append(chunk)
  ##  i = end - overlap

for j, chunk in enumerate(chunks):
    print(f"chunks: {j+1}-> {chunk}")

doc.close()