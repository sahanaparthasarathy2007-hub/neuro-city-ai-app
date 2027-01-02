
import streamlit as st
import joblib
import numpy as np
import os


def fire_prediction():

    st.header("🔥 Fire Risk Classification")

    st.write(
        "Enter weather and fire-related details."
    )

    model_path = os.path.join(
        "models", "fire_model.joblib"
    )

    if not os.path.exists(model_path):
        st.error("Fire model file not found!")
        return

    model = joblib.load(model_path)

    col1, col2 = st.columns(2)

    with col1:
        x = st.number_input("X Location", value=7.0)
        y = st.number_input("Y Location", value=5.0)
        ffmc = st.number_input("FFMC", value=86.0)
        dmc = st.number_input("DMC", value=26.0)
        dc = st.number_input("DC", value=94.0)

    with col2:
        isi = st.number_input("ISI", value=5.0)
        temp = st.number_input("Temperature (°C)", value=25.0)
        rh = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=50.0)
        wind = st.number_input("Wind Speed", value=5.0)
        rain = st.number_input("Rainfall", value=0.0)

    if st.button("Classify Fire Risk"):

        input_data = np.array([[
            x, y, ffmc, dmc, dc,
            isi, temp, rh, wind, rain
        ]])

        try:
            prediction = model.predict(input_data)[0]

            st.subheader("Classification Result")
            st.success(f"Fire Category: {prediction}")

            st.info(
                "Academic prototype based on historical forest-fire data. "
                "Not an official fire warning."
            )

        except Exception as e:
            st.error(f"Prediction Error: {e}")
