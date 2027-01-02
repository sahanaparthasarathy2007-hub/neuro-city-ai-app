
import os
import streamlit as st
import numpy as np
import joblib


def flood_prediction():

    st.title("🌊 Flood Risk Prediction")

    st.write(
        "Enter environmental details to estimate flood risk."
    )

    model_path = os.path.join("models", "flood_model.joblib")
    labels_path = os.path.join("models", "risk_labels.joblib")

    # Check model files
    if not os.path.isfile(model_path):
        st.error("Flood model file is missing: models/flood_model.joblib")
        return

    if not os.path.isfile(labels_path):
        st.error("Risk labels file is missing: models/risk_labels.joblib")
        return

    # Load trained model
    try:
        model = joblib.load(model_path)
        risk_labels = joblib.load(labels_path)

    except Exception as error:
        st.error("Unable to load the flood model.")
        st.code(str(error))
        return

    st.subheader("Environmental Information")

    col1, col2 = st.columns(2)

    with col1:
        rainfall = st.number_input(
            "Rainfall (mm)", min_value=0.0, value=50.0
        )

        water_level = st.number_input(
            "Water Level (m)", min_value=0.0, value=2.0
        )

        humidity = st.number_input(
            "Humidity (%)",
            min_value=0.0,
            max_value=100.0,
            value=60.0
        )

    with col2:
        drainage_capacity = st.number_input(
            "Drainage Capacity", min_value=0.0, value=50.0
        )

        elevation = st.number_input(
            "Elevation (m)", value=10.0
        )

        distance_to_river = st.number_input(
            "Distance to River (km)", min_value=0.0, value=2.0
        )

    if st.button("Predict Flood Risk"):

        input_data = np.array([[
            rainfall,
            water_level,
            humidity,
            drainage_capacity,
            elevation,
            distance_to_river
        ]], dtype=float)

        try:
            prediction = model.predict(input_data)[0]

            if isinstance(risk_labels, dict):
                risk = risk_labels.get(
                    prediction,
                    risk_labels.get(int(prediction), str(prediction))
                )
            else:
                risk = str(prediction)

            st.subheader("Prediction Result")

            risk_text = str(risk).strip().lower()

            if risk_text == "high":
                st.error("🔴 Estimated Flood Risk: HIGH")

            elif risk_text == "medium":
                st.warning("🟠 Estimated Flood Risk: MEDIUM")

            elif risk_text == "low":
                st.success("🟢 Estimated Flood Risk: LOW")

            else:
                st.info(f"Estimated Flood Risk: {risk}")

            st.caption(
                "Academic prototype only. This result is not an official "
                "flood warning or a guarantee of future conditions."
            )

        except Exception as error:
            st.error("Flood prediction failed.")
            st.code(str(error))

