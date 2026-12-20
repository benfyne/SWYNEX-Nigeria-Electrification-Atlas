
import pandas as pd

# Load the original dataset
df = pd.read_csv(
    "data/raw/nea-mv-distribution-lines-rivers.csv"
)

# Columns containing categorical text
columns_to_check = [
    "pline_name",
    "pline_type",
    "pline_cond",
    "pole_type",
    "pole_condi",
    "substation"
]

print("\nTEXT CONSISTENCY REVIEW")
print("=" * 60)

# Examine the values in each column
for column in columns_to_check:

    print(f"\nCOLUMN: {column}")
    print("-" * 50)

    print(df[column].value_counts(dropna=False).to_string())

    # Check for unnecessary spaces
    if df[column].dtype == "object":

        spaces = (
            df[column].dropna() !=
            df[column].dropna().str.strip()
        ).sum()

        print("\nValues with unnecessary spaces:", spaces)

print("\n" + "=" * 60)
print("TEXT CONSISTENCY REVIEW COMPLETED")
