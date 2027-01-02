
import pandas as pd
import joblib

from sklearn.ensemble import IsolationForest

# Load dataset
data = pd.read_csv("dataset/flood_data.csv")

# Select numerical features
features = [
    "rainfall_mm",
    "water_level_m",
    "humidity",
    "drainage_capacity",
    "elevation_m",
    "distance_to_river_km"
]

X = data[features]

print("Dataset loaded successfully!")

# Create Isolation Forest model
model = IsolationForest(
    n_estimators=100,
    contamination=0.05,
    random_state=42
)

# Train anomaly detection model
model.fit(X)

# Detect anomalies
data["anomaly_result"] = model.predict(X)

# Convert results into readable labels
data["anomaly_status"] = data["anomaly_result"].map({
    1: "Normal",
    -1: "Anomaly"
})

# Save anomaly results
data.to_csv("reports/anomaly_results.csv", index=False)

# Save trained model
joblib.dump(model, "models/anomaly_model.joblib")

# Display results
print("\nAnomaly detection completed!")

print("\nAnomaly Summary:")
print(data["anomaly_status"].value_counts())

print("\nAnomaly records:")
print(data[data["anomaly_status"] == "Anomaly"].head())

print("\nModel saved successfully!")
print("Results saved in reports/anomaly_results.csv")
