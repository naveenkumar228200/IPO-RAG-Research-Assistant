
import pandas as pd
from pathlib import Path

input_path = Path("data/processed/financial_statement.csv")
output_path = Path("data/processed/financial_statement_clean.csv")

df = pd.read_csv(input_path, dtype=str).fillna("")

# Remove unnecessary spaces
for column in df.columns:
    df[column] = df[column].str.strip()

# Remove header rows and section headings
header_rows = [
    "Annexure V",
    "Particulars",
    "ASSETS",
    "Non-current assets",
    "Current assets",
    "Financial assets",
    "EQUITY AND LIABILITIES",
    "Equity",
    "Liabilities",
    "Non-current liabilities",
    "Current liabilities",
    "Financial liabilities"
]

df = df[~df["particulars"].isin(header_rows)].copy()

# Join the two-line trade payables description
for i in range(len(df) - 1):
    current = df.iloc[i]["particulars"]
    following = df.iloc[i + 1]["particulars"]

    if (
        current.endswith("small")
        and following == "enterprises"
    ):
        df.iloc[i, df.columns.get_loc("particulars")] = (
            current + " " + following
        )

        df.iloc[i + 1, df.columns.get_loc("particulars")] = ""

# Remove the row that only contained "enterprises"
df = df[df["particulars"] != ""].copy()

# Reset row numbering
df.reset_index(drop=True, inplace=True)

# Save cleaned data
df.to_csv(output_path, index=False)

print("Cleaned financial table saved!")
print(df.to_string(index=False))
print("\nSaved at:", output_path)
