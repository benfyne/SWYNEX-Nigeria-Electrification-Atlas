import pandas as pd
import os

# Location of the original datasets
data_folder = "data/raw"

# List all CSV files
files = [file for file in os.listdir(data_folder) if file.endswith(".csv")]

# Inspect each dataset
for file in files:
    file_path = os.path.join(data_folder, file)

    df = pd.read_csv(file_path)

    print("\n" + "=" * 60)
    print(f"DATASET: {file}")
    print("=" * 60)

    print(f"Rows: {df.shape[0]}")
    print(f"Columns: {df.shape[1]}")

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nMissing values:")
    print(df.isnull().sum())