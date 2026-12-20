
import pandas as pd

files = [
    "data/cleaned/mv_distribution_lines_cleaned.csv",
    "data/cleaned/hv_transmission_lines_cleaned.csv"
]

for file in files:
    df = pd.read_csv(file)

    if "fid" in df.columns and "FID" not in df.columns:
        df.rename(columns={"fid": "FID"}, inplace=True)
        df.to_csv(file, index=False)
        print(f"Fixed FID column: {file}")
    elif "FID" in df.columns:
        print(f"Already correct: {file}")
    else:
        print(f"REVIEW REQUIRED: {file}")

print("\nFID COLUMN CORRECTION COMPLETED")
