
import pymupdf
from pathlib import Path

pdf_path = Path("data/raw/swara_baby_drhp.pdf.pdf")

doc = pymupdf.open(pdf_path)
page = doc[329]

strategies = ["lines", "lines_strict", "text"]

for strategy in strategies:
    print("\nStrategy:", strategy)
    print("-" * 50)

    tabs = page.find_tables(
        strategy=strategy
    )

    print("Tables found:", len(tabs.tables))

    for i, table in enumerate(tabs.tables):
        print(
            f"Table {i + 1}: "
            f"Rows={table.row_count}, "
            f"Columns={table.col_count}"
        )

        data = table.extract()

        for row in data[:8]:
            print(row)

doc.close()
