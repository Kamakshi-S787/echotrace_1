import streamlit as st

# Page configuration
st.set_page_config(
    page_title="EchoTrace",
    page_icon="🌊",
    layout="wide"
)

# Title
st.title("🌊 ECHOTRACE")
st.subheader("AI-Powered Marine Debris & Anomaly Detection")

st.divider()

# Detection summary
st.subheader("📊 Detection Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Detections", "12")

with col2:
    st.metric("Marine Debris", "8")

with col3:
    st.metric("Other Anomalies", "4")

st.divider()

# Current detection
st.subheader("🔍 Latest Detection")

col1, col2 = st.columns(2)

with col1:
    st.write("**Detection:** Marine Debris")
    st.write("**Confidence:** 92%")
    st.write("**Latitude:** 13.08")
    st.write("**Longitude:** 80.27")

with col2:
    st.success("Detection confirmed")
    st.write("Status: Active")

st.divider()

# Map section
st.subheader("🗺️ Detection Location")

map_data = {
    "lat": [13.08, 13.082, 13.075, 13.085, 13.078],
    "lon": [80.27, 80.275, 80.265, 80.28, 80.268]
}

st.map(map_data)

st.divider()

st.caption("EchoTrace — AI-powered Side-Scan Sonar Anomaly Detection")