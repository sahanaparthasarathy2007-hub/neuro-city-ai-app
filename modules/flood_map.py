
import pandas as pd
import plotly.express as px


def create_flood_map(data):

    locations = pd.DataFrame({
        "location": [
            "Zone 1", "Zone 2", "Zone 3",
            "Zone 4", "Zone 5", "Zone 6"
        ],
        "latitude": [
            13.0827, 13.0674, 13.0569,
            13.0475, 13.0358, 13.0250
        ],
        "longitude": [
            80.2707, 80.2376, 80.2425,
            80.2490, 80.2550, 80.2600
        ]
    })

    sample = data.head(6).reset_index(drop=True)

    locations = locations.iloc[:len(sample)].copy()

    locations["rainfall_mm"] = sample["rainfall_mm"].values
    locations["flood_risk"] = sample["flood_risk"].values

    fig = px.scatter_map(
        locations,
        lat="latitude",
        lon="longitude",
        color="flood_risk",
        size="rainfall_mm",
        hover_name="location",
        hover_data=[
            "rainfall_mm",
            "flood_risk",
            "latitude",
            "longitude"
        ],
        color_discrete_map={
            "Low": "green",
            "Medium": "orange",
            "High": "red"
        },
        zoom=11,
        center={
            "lat": 13.0569,
            "lon": 80.2425
        },
        map_style="open-street-map",
        title="NEURO CITY AI - Interactive Flood Risk Map"
    )

    fig.update_layout(
        height=600,
        margin={"r": 0, "t": 50, "l": 0, "b": 0},
        legend_title_text="Flood Risk Level"
    )

    return fig
