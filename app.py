
import streamlit as st
import pandas as pd
import joblib

# Page configuration
st.set_page_config(
    page_title="AI Intrusion Detection System",
    page_icon="🛡️",
    layout="wide"
)

# Load models and encoders
rf_model = joblib.load("model.pkl")
iso_model = joblib.load("iso_model.pkl")
label_encoder = joblib.load("label_encoder.pkl")
cat_encoders = joblib.load("cat_encoders.pkl")

# Header
st.title("🛡️ AI Network Intrusion Detection System")
st.markdown("Machine Learning based intrusion detection using the **NSL-KDD dataset**.")

st.divider()

# File uploader
uploaded_file = st.file_uploader(
    "Upload Network Traffic CSV",
    type=["csv"]
)

if uploaded_file is not None:

    # Load uploaded CSV
    data = pd.read_csv(uploaded_file)

    st.subheader("Uploaded Data Preview")
    st.dataframe(data.head(10), use_container_width=True)

    # Encode categorical columns
    for col, encoder in cat_encoders.items():
        if col in data.columns:
            data[col] = encoder.transform(data[col])

    # Keep a clean feature copy for model predictions
    features = data.copy()

    # ---- Isolation Forest (Anomaly Detection) ----
    anomaly_preds = iso_model.predict(features)

    data["Anomaly Detection"] = [
        "Anomaly" if x == -1 else "Normal"
        for x in anomaly_preds
    ]

    # ---- Random Forest (Attack Classification) ----
    rf_predictions = rf_model.predict(features)

    data["Prediction"] = label_encoder.inverse_transform(rf_predictions)

    # Threat scoring
    data["Threat Score"] = data["Prediction"].apply(
        lambda x: 0 if x == "normal" else 90
    )

    st.divider()

    # Metrics
    total_connections = len(data)
    detected_attacks = sum(data["Prediction"] != "normal")
    detected_anomalies = sum(data["Anomaly Detection"] == "Anomaly")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Connections", total_connections)
    col2.metric("Detected Attacks", detected_attacks)
    col3.metric("Anomalies Detected", detected_anomalies)

    st.divider()

    # Results table
    st.subheader("Detection Results")

    st.dataframe(
        data,
        use_container_width=True
    )

    # Attack distribution chart
    st.subheader("Attack Distribution")

    attack_counts = data["Prediction"].value_counts()

    st.bar_chart(attack_counts)

else:
    st.info("Upload a network traffic CSV file to start intrusion detection.")
