
import pandas as pd

df = pd.read_csv("dataset/indofloods_integrated.csv")

print("TOTAL ROWS:", len(df))
print("TOTAL COLUMNS:", len(df.columns))

print("\nMISSING VALUES:")
missing = df.isnull().sum()
print(missing[missing > 0].sort_values(ascending=False))

print("\nDUPLICATE ROWS:")
print(df.duplicated().sum())

print("\nDATA TYPES:")
print(df.dtypes.to_string())

print("\nFLOOD TYPE COUNTS:")
print(df["Flood Type"].value_counts(dropna=False))

print("\nNUMERIC DATA SUMMARY:")
print(df.select_dtypes(include="number").describe().to_string())
