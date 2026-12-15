
import pymupdf
from pathlib import Path
import re

file_path = Path("data/raw/swara_baby_drhp.pdf.pdf")

doc = pymupdf.open(file_path)

page_number = 44
page = doc[page_number - 1]

text = page.get_text("text")
print(repr(text[:1500]))
# Preserve paragraph boundaries while cleaning
text = "\n".join(
    line.strip() for line in text.splitlines()
)

# Split paragraphs
paragraphs = re.split(r"\n\s*\n", text)

# Remove empty paragraphs
paragraphs = [p.strip() for p in paragraphs if p.strip()]
print("Total paragraphs:", len(paragraphs))

for i, p in enumerate(paragraphs):
    print(f"Paragraph {i+1}: {len(p)} characters")

chunk_size = 500

chunks = []
current_chunk = ""

for p in paragraphs:

    if len(current_chunk) + len(p) + 2 <= chunk_size:
        current_chunk += p + "\n\n"

    else:
        if current_chunk:
            chunks.append(current_chunk.strip())

        current_chunk = p + "\n\n"

if current_chunk:
    chunks.append(current_chunk.strip())

# Display chunks
for i, chunk in enumerate(chunks):

    print(f"\n{'=' * 30}")
    print(f"CHUNK {i + 1}")
    print(f"Characters: {len(chunk)}")
    print(f"{'=' * 30}")

    print(chunk)

doc.close()
