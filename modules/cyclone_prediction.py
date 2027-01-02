import streamlit as st
import joblib
import numpy as np
import os


def cyclone_prediction():

    st.header("🌀 Cyclone Intensity Classification")

    st.write(
        "Enter cyclone details to classify its historical intensity level."
    )

    model_path = os.path.join(
        "models", "cyclone_model.joblib"
    )

    if not os.path.exists(model_path):
        st.error("Cyclone model file not found!")
        return

    model = joblib.load(model_path)

    col1, col2 = st.columns(2)

    with col1:
        latitude = st.number_input(
            "Latitude",
            value=10.0
        )

        longitude = st.number_input(
            "Longitude",
            value=80.0
        )

    with col2:
        wind_speed = st.number_input(
            "Wind Speed (knots)",
            min_value=0.0,
            value=50.0
        )

        pressure = st.number_input(
            "Atmospheric Pressure (hPa)",
            min_value=800.0,
            max_value=1100.0,
            value=990.0
        )

    if st.button("Classify Cyclone Intensity"):

        input_data = np.array([[
            latitude,
            longitude,
            wind_speed,
            pressure
        ]])

        try:
            prediction = model.predict(input_data)[0]

            st.subheader("Classification Result")
            st.success(f"Cyclone Intensity Category: {prediction}")

            st.info(
                "Academic prototype classification based on "
                "historical cyclone records. Not a live cyclone warning."
            )

        except Exception as e:
            st.error(f"Prediction Error: {e}")
