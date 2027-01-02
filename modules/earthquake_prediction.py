
import streamlit as st
import joblib
import numpy as np
import os


def earthquake_prediction():

    st.header("🌍 Earthquake Risk Classification")

    st.write(
        "Enter earthquake details to classify its magnitude category."
    )

    model_path = os.path.join(
        "models", "earthquake_model.joblib"
    )

    if not os.path.exists(model_path):
        st.error("Earthquake model file not found!")
        return

    model = joblib.load(model_path)

    col1, col2 = st.columns(2)

    with col1:
        latitude = st.number_input(
            "Latitude", value=10.0
        )

        longitude = st.number_input(
            "Longitude", value=80.0
        )

    with col2:
        depth = st.number_input(
            "Depth (km)", min_value=0.0, value=10.0
        )

        magnitude = st.number_input(
            "Magnitude", min_value=0.0, max_value=10.0,
            value=4.0
        )

    if st.button("Classify Earthquake Risk"):

        input_data = np.array([[
            latitude, longitude, depth, magnitude
        ]])

        try:
            prediction = model.predict(input_data)[0]

            st.subheader("Classification Result")
            st.success(
                f"Earthquake Magnitude Category: {prediction}"
            )

            st.info(
                "Academic prototype based on historical earthquake "
                "records. It does not predict future earthquakes."
            )

        except Exception as e:
            st.error(f"Prediction Error: {e}")
