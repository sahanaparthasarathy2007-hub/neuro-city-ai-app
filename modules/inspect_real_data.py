
import pandas as pd

files = [
    "dataset/catchment_characteristics_indofloods.csv",
    "dataset/floodevents_indofloods.csv",
    "dataset/precipitation_variables_indofloods.csv"
]

for file in files:
    print("\n" + "=" * 60)
    print("FILE:", file)

    try:
        df = pd.read_csv(file)

        print("Shape:", df.shape)
        print("\nColumn Names:")
        print(df.columns.tolist())

        print("\nFirst 3 Records:")
        print(df.head(3).to_string())

    except Exception as e:
        print("Error:", e)
