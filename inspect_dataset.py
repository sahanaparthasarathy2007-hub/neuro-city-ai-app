
import pandas as pd
from pathlib import Path

folder = Path("dataset")

csv_files = list(folder.glob("*.csv"))

print("TOTAL CSV FILES:", len(csv_files))

for file in csv_files:
    print("\n" + "=" * 50)
    print("FILE NAME:", file.name)

    try:
        data = pd.read_csv(file)

        print("Rows and Columns:", data.shape)
        print("Column Names:")
        print(data.columns.tolist())

        print("\nFirst 5 Records:")
        print(data.head())

    except Exception as e:
        print("Error reading file:", e)

print("\nDataset inspection completed!")
