
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder

# Load dataset
data = pd.read_csv("dataset/flood_data.csv")

print("Original Dataset Shape:", data.shape)

# Remove duplicate records
data = data.drop_duplicates()

# Handle missing values
data = data.dropna()

# Encode flood risk categories
encoder = LabelEncoder()
data["flood_risk"] = encoder.fit_transform(data["flood_risk"])

# Separate input and output
X = data.drop("flood_risk", axis=1)
y = data["flood_risk"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# Save processed datasets
X_train.to_csv("dataset/X_train.csv", index=False)
X_test.to_csv("dataset/X_test.csv", index=False)

y_train.to_csv("dataset/y_train.csv", index=False)
y_test.to_csv("dataset/y_test.csv", index=False)

print("\nData preprocessing completed successfully!")
print("Training records:", len(X_train))
print("Testing records:", len(X_test))
print("Input features:", list(X.columns))
print("Risk encoding:", dict(zip(encoder.classes_, encoder.transform(encoder.classes_))))
