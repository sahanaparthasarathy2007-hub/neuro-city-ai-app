
import streamlit as st
import joblib
import numpy as np
import os

st.set_page_config(
    page_title="NEURO CITY AI",
    page_icon="🌊",
    layout="wide"
)

st.title("🌊 NEURO CITY AI")
st.header("AI-Based Flood Prediction")

st.write(
    "Enter environmental details to estimate the flood risk level."
)

model_path = os.path.join("models", "flood_model.joblib")
labels_path = os.path.join("models", "risk_labels.joblib")

if os.path.exists(model_path) and os.path.exists(labels_path):

    model = joblib.load(model_path)
    risk_labels = joblib.load(labels_path)

    st.subheader("Environmental Input Details")

    col1, col2 = st.columns(2)

    with col1:
        rainfall = st.number_input(
            "Rainfall (mm)",
            min_value=0.0,
            value=50.0
        )

        water_level = st.number_input(
            "Water Level (m)",
            min_value=0.0,
            value=2.0
        )

        drainage_capacity = st.number_input(
            "Drainage Capacity",
            min_value=0.0,
            value=50.0
        )

    with col2:
        elevation = st.number_input(
            "Elevation (m)",
            value=10.0
        )

        soil_moisture = st.number_input(
            "Soil Moisture (%)",
            min_value=0.0,
            max_value=100.0,
            value=40.0
        )

        population_density = st.number_input(
            "Population Density",
            min_value=0.0,
            value=1000.0
        )

    if st.button("Predict Flood Risk"):

        input_data = np.array([[
            rainfall,
            water_level,
            drainage_capacity,
            elevation,
            soil_moisture,
            population_density
        ]])

        try:
            prediction = model.predict(input_data)[0]

            if isinstance(risk_labels, dict):
                risk = risk_labels.get(prediction, str(prediction))
            else:
                risk = str(prediction)

            st.subheader("Prediction Result")
            st.success(f"Estimated Flood Risk: {risk}")

            st.info(
                "This is an academic prototype prediction. "
                "It is not an official flood warning."
            )

        except Exception as e:
            st.error(f"Prediction error: {e}")

else:
    st.error(
        "Model files not found. Please check the models folder."
    )
