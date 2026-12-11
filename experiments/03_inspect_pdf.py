
import pymupdf
from pathlib import Path

pdf_path = Path("data/raw/swara_baby_drhp.pdf.pdf")

doc = pymupdf.open(pdf_path)
page = doc[329]

# Get words along with their positions
words = page.get_text("words", sort=True)

# Find the financial table boundary
tables = page.find_tables(strategy="lines")
table_bbox = tables.tables[0].bbox

print("Financial table boundary:", table_bbox)
print("\nWords inside the financial table:\n")

# Keep only words inside the table
table_words = [
    word for word in words
    if (
        table_bbox[0] <= word[0] <= table_bbox[2]
        and table_bbox[1] <= word[1] <= table_bbox[3]
    )
]

# Group words by their vertical position
lines = {}

for word in table_words:
    x0, y0, x1, y1, text = word[:5]

    y_position = round(y0, 1)

    lines.setdefault(y_position, []).append(
        (round(x0, 1), text)
    )

# Print each line from left to right
for y_position in sorted(lines):
    row_words = sorted(lines[y_position], key=lambda item: item[0])

    print(f"\nY={y_position}:")
    print(row_words)

doc.close()
