
import pandas as pd

# Load the three datasets
events = pd.read_csv("dataset/floodevents_indofloods.csv")
rainfall = pd.read_csv("dataset/precipitation_variables_indofloods.csv")
catchment = pd.read_csv("dataset/catchment_characteristics_indofloods.csv")

print("Original dataset sizes:")
print("Flood events:", events.shape)
print("Rainfall:", rainfall.shape)
print("Catchment:", catchment.shape)

# Check duplicate IDs
if events["EventID"].duplicated().any():
    raise ValueError("Duplicate EventID found in flood events")

if rainfall["EventID"].duplicated().any():
    raise ValueError("Duplicate EventID found in rainfall data")

if catchment["GaugeID"].duplicated().any():
    raise ValueError("Duplicate GaugeID found in catchment data")

# Extract GaugeID from EventID
events["GaugeID"] = events["EventID"].str.extract(
    r"(INDOFLOODS-gauge-\d+)"
)

# Merge flood events and rainfall using EventID
combined = pd.merge(
    events,
    rainfall,
    on="EventID",
    how="inner",
    validate="one_to_one"
)

# Merge catchment information using GaugeID
combined = pd.merge(
    combined,
    catchment,
    on="GaugeID",
    how="left",
    validate="many_to_one"
)

# Save integrated dataset
output_file = "dataset/indofloods_integrated.csv"
combined.to_csv(output_file, index=False)

print("\nIntegration completed!")
print("Final dataset shape:", combined.shape)
print("Saved file:", output_file)
print("Missing values:", combined.isnull().sum().sum())
print("\nFirst 5 records:")
print(combined.head().to_string())
