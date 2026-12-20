
import pandas as pd

# Load the original dataset
df = pd.read_csv(
    "data/raw/nea-mv-distribution-lines-rivers.csv"
)

# Display column names and data types
print("\nMV DATASET COLUMN REVIEW")
print("=" * 60)

print("\nCOLUMN DATA TYPES")

print(df.dtypes)

# Display a structured summary
print("\nDATASET INFORMATION")

df.info()

print("\n" + "=" * 60)
print("COLUMN REVIEW COMPLETED")
