import pymupdf
from pathlib import Path
import re
file_path = Path("data/raw/swara_baby_drhp.pdf.pdf")
doc = pymupdf.open(file_path)  

page_numer = 50;
page = doc[page_numer-1]

raw_text = page.get_text("text")

text = re.sub(r"[ \t]+"," ",raw_text)
text = re.sub(r"\n{3,}","\n\n",text)
text = "\n".join(line.strip() for line in text.splitlines())
##text = re.sub(r"(?<![,!?:;])\n(?!\n)"," ",text)
print("Raw text\n")
print("=" * 50)
print(raw_text[:1000])
print("total charcter: ",len(raw_text))


print("\nclean text\n")
print("="*50)
print(text)
print("length of chaarcter after cleaning",len(text))
chunk_size = 100
chunks = []
for i in range(0,len(raw_text),chunk_size):
    end = i +chunk_size
    chunk = raw_text[i:end]
    chunks.append(chunk)

for i,chunk in enumerate(chunks):
    print(f"chunks{i+1} : {chunk}")

doc.close()