# =========================
# IMPORT LIBRARIES
# =========================

import streamlit as st
import pandas as pd
import pickle

# =========================
# LOAD MODEL
# =========================

model = pickle.load(open("model/disease_model.pkl", "rb"))

# =========================
# LOAD DATASET
# =========================

data = pd.read_csv("dataset/Training.csv")

# Remove unwanted columns
data = data.loc[:, ~data.columns.str.contains('^Unnamed')]

# Get symptom columns
symptoms = data.columns[:-1]

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="Disease Prediction System",
    page_icon="🩺",
    layout="centered"
)

# =========================
# TITLE
# =========================

st.title("🩺 AI-Based Disease Prediction System")

st.write(
    "Predict diseases from symptoms and explore possible symptoms of diseases."
)

# =========================
# SECTION 1
# DISEASE PREDICTION
# =========================

st.header("🔍 Predict Disease From Symptoms")

selected_symptoms = st.multiselect(
    "Select Symptoms",
    symptoms
)

if st.button("Predict Disease"):

    # Create input list
    input_data = [0] * len(symptoms)

    # Mark selected symptoms
    for symptom in selected_symptoms:
        index = list(symptoms).index(symptom)
        input_data[index] = 1

    # Convert to DataFrame
    input_df = pd.DataFrame([input_data], columns=symptoms)

    # Predict
    prediction = model.predict(input_df)

    # Show result
    st.success(f"Predicted Disease: {prediction[0]}")

# =========================
# SECTION 2
# DISEASE → SYMPTOMS
# =========================

st.header("🦠 View Possible Symptoms of a Disease")

# Get disease names
diseases = sorted(data["prognosis"].unique())

selected_disease = st.selectbox(
    "Select Disease",
    diseases
)

if st.button("Show Symptoms"):

    # Get rows matching disease
    disease_data = data[data["prognosis"] == selected_disease]

    # Get first row
    row = disease_data.iloc[0]

    # Extract symptoms with value 1
    disease_symptoms = []

    for symptom in symptoms:
        if row[symptom] == 1:
            disease_symptoms.append(symptom)

    # Display symptoms
    st.subheader(f"Possible Symptoms of {selected_disease}")

    for symptom in disease_symptoms:
        st.write(f"✅ {symptom}")