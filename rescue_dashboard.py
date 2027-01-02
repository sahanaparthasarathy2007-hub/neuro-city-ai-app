
import streamlit as st
import pandas as pd

from modules.emergency_sos import get_emergency_reports


def show_rescue_dashboard():

    st.title("🚑 Rescue Management Dashboard")

    st.write(
        "Monitor and review citizen emergency reports."
    )

    reports = get_emergency_reports()

    if not reports:
        st.info("No emergency reports available.")
        return

    columns = [
        "Report ID",
        "Citizen Name",
        "Emergency Type",
        "Location",
        "Message",
        "Reported Time"
    ]

    df = pd.DataFrame(reports, columns=columns)

    st.subheader("Emergency Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total SOS Reports", len(df))

    with col2:
        st.metric(
            "Flood Emergencies",
            len(df[df["Emergency Type"] == "Flood"])
        )

    with col3:
        st.metric(
            "Trapped Persons",
            len(df[df["Emergency Type"] == "Trapped Person"])
        )

    st.subheader("Citizen Emergency Reports")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    st.warning(
        "This dashboard displays locally stored reports. "
        "It is not connected to an actual rescue service."
    )
