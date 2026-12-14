import pymupdf
from pathlib import Path
import re

file_path = Path("data/raw/swara_baby_drhp.pdf.pdf")
doc = pymupdf.open(file_path)


page_number = 50
page = doc[page_number-1]
text = page.get_text("text")

text = "\n".join(line.strip() for line in text.splitlines())

sentences = re.split(r'(?<=[.!?])\s+',text.strip())

chunk_size = 50
chunks = []
current_chunk = ""

for i in sentences:
    if len(current_chunk)+len(i)<= chunk_size:
        current_chunk += i+ " "
    else:
        if current_chunk:
            chunks.append(current_chunk.strip())
        current_chunk = i+" "
if current_chunk:
    chunks.append(current_chunk.strip())
for i, chunk in enumerate(chunks):
    print(f"\n{'=' * 30}")
    print(f"CHUNK {i + 1} | Characters: {len(chunk)}")
    print(f"{'=' * 30}")
    print(chunk)  

