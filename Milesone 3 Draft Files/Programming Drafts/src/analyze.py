# written by Tristen Garcia
# W2029021

import pandas as pd
from pathlib import Path

def analyze_dataset(file_name):
    project_root = Path(__file__).resolve().parent.parent
    csv_file = project_root / "data" / "processed" / file_name

    print("\n" + "=" * 50)
    print(f"DATASET: {file_name.upper()}")
    print("=" * 50)

    if not csv_file.exists():
        print(f"Error: {csv_file} was not found.")
        return

    df = pd.read_csv(csv_file)

    if df.empty:
        print("The dataset is empty.")
        return

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nDataset Information:")
    df.info()

    print("\nSummary Statistics:")
    print(df.describe())

    print("\nColumn Names:")
    print(df.columns.tolist())


def main():
    datasets = [
        "batting_clean.csv",
        "people_clean.csv",
        "salary_adjusted.csv",
    ]

    for file_name in datasets:
        analyze_dataset(file_name)


if __name__ == "__main__":
    main()