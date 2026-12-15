import pymupdf
from pathlib import Path

file_path = Path("data/raw/swara_baby_drhp.pdf.pdf")
doc = pymupdf.open(file_path)
page_number = 50
page = doc[page_number-1]
text = page.get_text("text")

separator = ["\n\n","\n"," ",""]
chunk_size = 200
chunks = []




def recursive_split(text,separator,chunk_size):
    sep = separator[0]
    if sep == "":
        return list(text)
    parts = text.split(sep)
    chunks = []
    for p in parts:
        if len(p)<chunk_size:
            chunks.append(p)
        else:
            r_m = separator[1:]
            if r_m:
                s_c = recursive_split(
                    p,
                    r_m,
                    chunk_size)
                chunks.extend(s_c)
            else:
                chunks.append(p)
    return chunks


chunks = recursive_split(text, separator, chunk_size)

print("\nTotal chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\nCHUNK {i + 1}")
    print("Characters:", len(chunk))
    print(chunk)
                



