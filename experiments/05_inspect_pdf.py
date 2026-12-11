
import pymupdf
from pathlib import Path

pdf_path = Path("data/raw/swara_baby_drhp.pdf.pdf")

doc = pymupdf.open(pdf_path)
page = doc[329]

# Detect the main financial table
tables = page.find_tables(strategy="lines")
if not tables.tables:
    raise ValueError("No table detected on this page.")

bbox = tables.tables[0].bbox
bbox = tables.tables[0].bbox

# Extract words and their coordinates
words = page.get_text("words", sort=True)

table_words = [
    word for word in words
    if bbox[0] <= word[0] <= bbox[2]
    and bbox[1] <= word[1] <= bbox[3]
]

# Sort words by vertical position
table_words.sort(key=lambda word: word[1])

# Group words with nearby vertical positions
rows = []

for word in table_words:
    x0, y0, x1, y1, text = word[:5]

    # Find an existing row within 1.5 points
    matching_row = None

    for row in rows:
        if abs(row["y"] - y0) <= 1.5:
            matching_row = row
            break

    if matching_row is None:
        matching_row = {
            "y": y0,
            "words": []
        }
        rows.append(matching_row)

    matching_row["words"].append((x0, text))
extracted_rows = []
# Assign words to the five table columns
for row in rows:
    columns = {
        "particulars": [],
        "notes": [],
        "fy2026": [],
        "fy2025": [],
        "fy2024": []
    }

    for x, text in sorted(row["words"]):
        if x < 300:
            columns["particulars"].append(text)
        elif x < 360:
            columns["notes"].append(text)
        elif x < 440:
            columns["fy2026"].append(text)
        elif x < 520:
            columns["fy2025"].append(text)
        else:
            columns["fy2024"].append(text)

    
    # Store each reconstructed row
    extracted_rows.append({
        "particulars": " ".join(columns["particulars"]),
        "notes": " ".join(columns["notes"]),
        "FY2026": " ".join(columns["fy2026"]),
        "FY2025": " ".join(columns["fy2025"]),
        "FY2024": " ".join(columns["fy2024"])
    })
import pandas as pd

df = pd.DataFrame(extracted_rows)

output_path = Path("data/processed/financial_statement.csv")

df.to_csv(output_path, index=False)

print("\nFinancial table saved successfully!")
print(df.head(10).to_string(index=False))
print("\nSaved at:", output_path)


doc.close()
