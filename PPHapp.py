import streamlit as st
import pandas as pd
from io import StringIO

# Page configuration
st.set_page_config(page_title="PPH Risk Predictor", page_icon="🤰", layout="centered")

# Custom CSS for maternal theme (baby pink background + black text)
st.markdown("""
    <style>
        body {
            background-color: #ffe6f2; /* baby pink */
            color: black;
        }
        .stApp {
            background-color: #ffe6f2;
        }
        .title {
            text-align: center;
            color: black;
            font-size: 2.2em;
            font-weight: bold;
        }
        .subtitle {
            text-align: center;
            font-size: 1.2em;
            color: #333333;
        }
        .result {
            padding: 15px;
            border-radius: 10px;
            font-weight: bold;
            text-align: center;
        }
        .low {background-color: #d4edda; color: #155724;}
        .moderate {background-color: #fff3cd; color: #856404;}
        .high {background-color: #f8d7da; color: #721c24;}
    </style>
""", unsafe_allow_html=True)

# Title and subtitle
st.markdown('<p class="title">🤱 Postpartum Hemorrhage (PPH) Risk Detection App</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">A maternal health support tool for nurses and healthcare workers</p>', unsafe_allow_html=True)
st.write("---")

# Input section
st.subheader("Enter Maternal Details 👩‍🍼")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Mother's Age (years)", min_value=15, max_value=50, value=28)
    hemoglobin = st.number_input("Hemoglobin Level (g/dL)", min_value=5.0, max_value=18.0, value=11.5)
    blood_pressure = st.number_input("Systolic BP (mmHg)", min_value=70, max_value=200, value=120)

with col2:
    spo2 = st.number_input("SpO₂ (%)", min_value=50, max_value=100, value=98)
    heart_rate = st.number_input("Heart Rate (bpm)", min_value=40, max_value=160, value=80)
    parity = st.selectbox("Number of Previous Deliveries", [0, 1, 2, 3, 4, "5+"])

# Calculate risk score (simple demo model)
if st.button("🔍 Predict PPH Risk"):
    risk_score = 0

    # Example rule-based logic
    if hemoglobin < 10:
        risk_score += 2
    elif hemoglobin < 12:
        risk_score += 1

    if blood_pressure < 90 or blood_pressure > 140:
        risk_score += 2

    if heart_rate > 100:
        risk_score += 2

    if spo2 < 94:
        risk_score += 1

    if parity == "5+":
        risk_score += 2
    elif parity >= 3:
        risk_score += 1

    if age > 35 or age < 18:
        risk_score += 1

    # Determine risk category
    if risk_score <= 2:
        risk_level = "Low Risk"
        css_class = "low"
    elif 3 <= risk_score <= 5:
        risk_level = "Moderate Risk"
        css_class = "moderate"
    else:
        risk_level = "High Risk"
        css_class = "high"

    st.markdown(f'<div class="result {css_class}">PPH Risk Level: {risk_level}</div>', unsafe_allow_html=True)

    # Prepare downloadable report
    report = f"""
    Postpartum Hemorrhage Risk Report
    ---------------------------------
    Mother's Age: {age} years
    Hemoglobin: {hemoglobin} g/dL
    Systolic BP: {blood_pressure} mmHg
    Heart Rate: {heart_rate} bpm
    SpO₂: {spo2}%
    Parity: {parity}

    Predicted Risk Level: {risk_level}
    """

    st.download_button(
        label="⬇️ Download Report",
        data=report,
        file_name="PPH_Risk_Report.txt",
        mime="text/plain"
    )

st.write("---")
st.caption("© 2025 Maternal Health Project | Built with 💖 using Streamlit")
