
import streamlit as st
import pandas as pd
import joblib
import os

from modules.flood_map import create_flood_map
from modules.safe_route import find_safe_route, LOCATIONS, FLOOD_RISK
from modules.emergency_sos import save_emergency_sos, get_emergency_reports
from modules.rescue_dashboard import show_rescue_dashboard
from modules.offline_sos import save_offline_sos, get_offline_reports

from modules.cyclone_prediction import cyclone_prediction
from modules.earthquake_prediction import earthquake_prediction
from modules.fire_prediction import fire_prediction


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="NEURO CITY AI",
    page_icon="🌊",
    layout="wide"
)

MODEL_PATH = "models/flood_model.joblib"
LABEL_PATH = "models/risk_labels.joblib"


# ---------------- LOAD FLOOD MODEL ----------------

@st.cache_resource
def load_model():
    model = joblib.load(MODEL_PATH)
    labels = joblib.load(LABEL_PATH)
    return model, labels


# ---------------- HOME PAGE ----------------

def show_home():

    st.title("🌊 NEURO CITY AI")

    st.subheader(
        "AI-Powered Urban Intelligence, Flood Prediction "
        "and Emergency Response Digital Twin"
    )

    st.write(
        "An AI-powered multi-disaster prediction "
        "and emergency response support system."
    )

    st.divider()

    st.header("Project Modules")

    col1, col2 = st.columns(2)

    with col1:
        st.info("🌧️ AI Flood Risk Prediction")
        st.info("🌀 Cyclone Classification")
        st.info("🌍 Earthquake Classification")
        st.info("🔥 Fire Classification")
        st.info("🧠 Environmental Anomaly Detection")

    with col2:
        st.info("🗺️ Flood Risk Mapping")
        st.info("🚗 Safe Route Finder")
        st.info("🚨 Emergency SOS Support")
        st.info("🏥 Rescue Management Dashboard")
        st.info("📴 Offline Emergency SOS")

    st.divider()

    st.success(
        "Welcome! Select a module from the sidebar "
        "to explore the application."
    )

    st.caption(
        "Academic prototype. Modules are developed "
        "and tested for demonstration purposes."
    )


# ---------------- FLOOD PREDICTION ----------------


def show_flood_prediction():

    st.title("🌊 AI-Based Flood Prediction")

    st.write(
        "Enter environmental details to estimate the flood risk "
        "using the trained machine learning model."
    )

    if not os.path.exists(MODEL_PATH):
        st.error("Flood model file not found!")
        return

    if not os.path.exists(LABEL_PATH):
        st.error("Risk label file not found!")
        return

    try:
        model, labels = load_model()

    except Exception as error:
        st.error("Unable to load flood model.")
        st.code(str(error))
        return

    required_features = [
        "rainfall_mm",
        "water_level_m",
        "humidity",
        "drainage_capacity",
        "elevation_m",
        "distance_to_river_km"
    ]

    features = list(
        getattr(model, "feature_names_in_", required_features)
    )

    if set(features) != set(required_features):
        st.error("Flood model features do not match.")
        st.write("Expected features:", required_features)
        st.write("Available features:", features)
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
        drainage = st.number_input(
            "Drainage Capacity", min_value=0.0, value=50.0
        )

        elevation = st.number_input(
            "Elevation (m)", value=10.0
        )

        distance = st.number_input(
            "Distance to River (km)", min_value=0.0, value=5.0
        )

    if st.button("🔍 Predict Flood Risk", type="primary"):

        input_values = {
            "rainfall_mm": rainfall,
            "water_level_m": water_level,
            "humidity": humidity,
            "drainage_capacity": drainage,
            "elevation_m": elevation,
            "distance_to_river_km": distance
        }

        try:
            input_data = pd.DataFrame([input_values])
            input_data = input_data[features]

            prediction = model.predict(input_data)[0]

            if isinstance(labels, dict):
                risk = labels.get(
                    prediction,
                    labels.get(str(prediction), str(prediction))
                )
            else:
                risk = str(prediction)

            st.divider()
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

            if hasattr(model, "predict_proba"):
                probabilities = model.predict_proba(input_data)[0]

                if hasattr(model, "classes_"):
                    probability_data = pd.DataFrame({
                        "Risk Category": [
                            labels.get(cls, str(cls))
                            if isinstance(labels, dict)
                            else str(cls)
                            for cls in model.classes_
                        ],
                        "Probability (%)": probabilities * 100
                    })

                    st.subheader("Flood Risk Probability")
                    st.bar_chart(
                        probability_data.set_index("Risk Category")
                    )

            st.subheader("Environmental Input Details")
            st.dataframe(input_data, use_container_width=True)

            st.info(
                "Academic prototype estimate based on the trained "
                "dataset. This is not an official live flood warning."
            )

        except Exception as error:
            st.error("Flood Prediction Error:")
            st.code(str(error))


# ---------------- ANOMALY DETECTION ----------------

def show_anomaly_detection():

    st.title("🧠 Environmental Anomaly Detection")

    st.write(
        "Isolation Forest identifies unusual environmental "
        "conditions from the given input values."
    )

    anomaly_path = "models/anomaly_model.joblib"

    if not os.path.exists(anomaly_path):
        st.error("Anomaly model file not found!")
        return

    try:

        anomaly_model = joblib.load(anomaly_path)

        st.subheader("Environmental Information")

        col1, col2 = st.columns(2)

        with col1:

            rainfall = st.number_input(
                "Rainfall (mm)",
                min_value=0.0,
                value=50.0,
                key="an_rain"
            )

            water_level = st.number_input(
                "Water Level (m)",
                min_value=0.0,
                value=2.0,
                key="an_water"
            )

            humidity = st.number_input(
                "Humidity (%)",
                min_value=0.0,
                max_value=100.0,
                value=60.0,
                key="an_humidity"
            )

        with col2:

            drainage = st.number_input(
                "Drainage Capacity",
                min_value=0.0,
                value=50.0,
                key="an_drainage"
            )

            elevation = st.number_input(
                "Elevation (m)",
                value=10.0,
                key="an_elevation"
            )

            distance = st.number_input(
                "Distance to River (km)",
                min_value=0.0,
                value=5.0,
                key="an_distance"
            )

        if st.button("Detect Anomaly", type="primary"):

            input_data = pd.DataFrame([{
                "rainfall_mm": rainfall,
                "water_level_m": water_level,
                "humidity": humidity,
                "drainage_capacity": drainage,
                "elevation_m": elevation,
                "distance_to_river_km": distance
            }])

            features = list(anomaly_model.feature_names_in_)
            input_data = input_data[features]

            result = anomaly_model.predict(input_data)[0]
            score = anomaly_model.decision_function(input_data)[0]

            st.subheader("Anomaly Detection Result")

            if result == -1:
                st.error("⚠️ Unusual Environmental Pattern Detected")
            else:
                st.success("✅ Normal Environmental Pattern")

            st.metric("Anomaly Score", round(float(score), 4))
            st.dataframe(input_data, use_container_width=True)

            st.info(
                "Academic anomaly detection result. "
                "It does not confirm an actual disaster."
            )

    except Exception as error:
        st.error(f"Anomaly Detection Error: {error}")


# ---------------- SIDEBAR NAVIGATION ----------------

st.sidebar.title("🌊 NEURO CITY AI")

page = st.sidebar.radio(
    "Select Module",
    [
        "Home",
        "Flood Prediction",
        "Cyclone Classification",
        "Earthquake Classification",
        "Fire Classification",
        "Anomaly Detection",
        "Flood Risk Map",
        "Safe Route Finder",
        "Emergency SOS",
        "Rescue Management Dashboard",
        "Offline Emergency SOS"
    ]
)


# ---------------- DISPLAY SELECTED PAGE ----------------

if page == "Home":

    show_home()


elif page == "Flood Prediction":

    show_flood_prediction()


elif page == "Cyclone Classification":

    cyclone_prediction()


elif page == "Earthquake Classification":

    earthquake_prediction()


elif page == "Fire Classification":

    fire_prediction()


elif page == "Anomaly Detection":

    show_anomaly_detection()


# ---------------- FLOOD RISK MAP ----------------

elif page == "Flood Risk Map":

    st.title("🗺️ Flood Risk Map")

    st.write(
        "Visual representation of simulated flood-risk "
        "locations in Chennai."
    )

    try:

        data = pd.read_csv("dataset/flood_data.csv")
        fig = create_flood_map(data)

        st.plotly_chart(fig, use_container_width=True)

        st.warning(
            "This map uses simulated demonstration coordinates, "
            "not actual flood locations."
        )

    except Exception as error:
        st.error(f"Flood Map Error: {error}")


# ---------------- SAFE ROUTE FINDER ----------------

elif page == "Safe Route Finder":

    st.title("🛣️ Safe Route Finder")

    st.write(
        "Find a safer route by avoiding simulated "
        "high flood-risk areas."
    )

    col1, col2 = st.columns(2)

    location_names = list(LOCATIONS.keys())

    with col1:

        start = st.selectbox(
            "Starting Location",
            location_names,
            index=0
        )

    with col2:

        destination = st.selectbox(
            "Destination",
            location_names,
            index=min(5, len(location_names) - 1)
        )

    if st.button("Find Safe Route", type="primary"):

        if start == destination:

            st.warning("Choose two different locations.")

        else:

            route = find_safe_route(start, destination)

            if route:

                st.success("Safe route found!")
                st.subheader("Suggested Route")

                for i, place in enumerate(route):

                    risk = FLOOD_RISK[place]

                    st.write(
                        f"{i + 1}. {place} — {risk} Risk"
                    )

                st.info(
                    "This is a simulated route using a sample "
                    "road network. It is not suitable for "
                    "real emergency navigation."
                )

            else:

                st.error("No route found.")


# ---------------- EMERGENCY SOS ----------------


elif page == "Emergency SOS":

    st.title("🚨 Citizen Emergency SOS")

    st.write(
        "Submit an emergency report and prepare an SMS alert."
    )

    citizen_name = st.text_input("Citizen Name")

    emergency_type = st.selectbox(
        "Emergency Type",
        [
            "Flood",
            "Cyclone",
            "Earthquake",
            "Fire",
            "Trapped Person",
            "Medical Emergency",
            "Food and Water Required",
            "Other"
        ]
    )

    location = st.text_input(
        "Current Location",
        placeholder="Enter your area or location"
    )

    message = st.text_area(
        "Emergency Message",
        placeholder="Describe your emergency..."
    )

    rescue_number = st.text_input(
        "Rescue Team Mobile Number",
        placeholder="Enter rescue team number"
    )

    if st.button("🚨 Submit SOS", type="primary"):

        if not citizen_name.strip() or not location.strip():

            st.error("Please enter your name and location.")

        elif not rescue_number.strip():

            st.error("Please enter a rescue team mobile number.")

        else:

            try:

                save_emergency_sos(
                    citizen_name,
                    emergency_type,
                    location,
                    message
                )

                from modules.emergency_sos import create_sms_link

                sms_link = create_sms_link(
                    rescue_number,
                    citizen_name,
                    emergency_type,
                    location,
                    message
                )

                st.success("Emergency report saved successfully!")

                st.markdown(
                    f"[📩 Open SMS Messages to Send SOS]({sms_link})"
                )

                st.info(
                    "Your SMS message is prepared. "
                    "Open Messages and press Send to send it."
                )

                st.warning(
                    "For immediate emergency assistance in India, call 112."
                )

            except Exception as error:

                st.error(f"SOS Error: {error}")


# ---------------- RESCUE DASHBOARD ----------------

elif page == "Rescue Management Dashboard":

    show_rescue_dashboard()


# ---------------- OFFLINE EMERGENCY SOS ----------------

elif page == "Offline Emergency SOS":

    st.title("📴 Offline Emergency SOS")

    st.write(
        "Store emergency details locally when internet "
        "connectivity is unavailable."
    )

    name = st.text_input(
        "Citizen Name",
        key="offline_name"
    )

    emergency = st.selectbox(
        "Emergency Type",
        [
            "Flood",
            "Cyclone",
            "Earthquake",
            "Fire",
            "Trapped Person",
            "Medical Emergency",
            "Food and Water Required",
            "Other"
        ],
        key="offline_emergency"
    )

    location = st.text_input(
        "Current Location",
        key="offline_location"
    )

    message = st.text_area(
        "Emergency Message",
        key="offline_message"
    )

    if st.button("Save Offline SOS", type="primary"):

        if not name.strip() or not location.strip():

            st.error("Enter your name and location.")

        else:

            try:

                save_offline_sos(
                    name,
                    emergency,
                    location,
                    message
                )

                st.success("SOS saved locally as Pending!")

            except Exception as error:

                st.error(f"Offline SOS Error: {error}")

    st.subheader("Saved Offline Reports")

    try:

        reports = get_offline_reports()

        if reports:

            offline_df = pd.DataFrame(
                reports,
                columns=[
                    "ID",
                    "Citizen Name",
                    "Emergency Type",
                    "Location",
                    "Message",
                    "Status",
                    "Created At"
                ]
            )

            st.dataframe(
                offline_df,
                use_container_width=True
            )

        else:

            st.info("No offline reports saved yet.")

    except Exception as error:

        st.error(f"Could not load offline reports: {error}")

    st.warning(
        "Reports are stored in the local database. "
        "Automatic mobile-to-server syncing is not implemented. "
        "For immediate help in India, call 112."
    )
