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

# Symptoms columns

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
    "Predict diseases from symptoms and interact with the healthcare assistant chatbot."
)

# =========================
# SECTION 1
# PREDICT DISEASE
# =========================

st.header("🔍 Predict Disease From Symptoms")

selected_symptoms = st.multiselect(
    "Select Symptoms",
    symptoms
)

predicted_disease = None

if st.button("Predict Disease"):

    # Create input data
    input_data = [0] * len(symptoms)

    # Mark selected symptoms
    for symptom in selected_symptoms:
        index = list(symptoms).index(symptom)
        input_data[index] = 1

    # Convert to dataframe
    input_df = pd.DataFrame([input_data], columns=symptoms)

    # Predict disease
    prediction = model.predict(input_df)

    predicted_disease = prediction[0]

    # Save prediction in session state
    st.session_state["last_prediction"] = predicted_disease

    # Display result
    st.success(f"Predicted Disease: {predicted_disease}")

# =========================
# SECTION 2
# DISEASE → SYMPTOMS
# =========================

st.header("🦠 View Possible Symptoms of a Disease")

# Disease names

diseases = sorted(data["prognosis"].unique())

selected_disease = st.selectbox(
    "Select Disease",
    diseases
)

if st.button("Show Symptoms"):

    disease_data = data[data["prognosis"] == selected_disease]

    row = disease_data.iloc[0]

    disease_symptoms = []

    for symptom in symptoms:
        if row[symptom] == 1:
            disease_symptoms.append(symptom)

    st.subheader(f"Possible Symptoms of {selected_disease}")

    for symptom in disease_symptoms:
        st.write(f"✅ {symptom}")

# =========================
# CHATBOT ASSISTANT
# =========================

st.header("💬 Healthcare Chatbot Assistant")

user_input = st.text_input(
    "Ask the assistant a question"
)

# =========================
# CHATBOT RESPONSES
# =========================

if user_input:

    user_input = user_input.lower()

    # Greeting
    if "hello" in user_input or "hi" in user_input:
        st.info("Hello! I am your healthcare assistant chatbot. How can I help you today?")

    # Symptoms question
    elif "symptoms" in user_input:

        if "last_prediction" in st.session_state:

            disease = st.session_state["last_prediction"]

            disease_data = data[data["prognosis"] == disease]
            row = disease_data.iloc[0]

            disease_symptoms = []

            for symptom in symptoms:
                if row[symptom] == 1:
                    disease_symptoms.append(symptom)

            st.write(f"Common symptoms of {disease} include:")

            for symptom in disease_symptoms:
                st.write(f"• {symptom}")

        else:
            st.warning("Please predict a disease first.")

    # Precautions
    elif "precaution" in user_input or "treatment" in user_input:

        if "last_prediction" in st.session_state:

            disease = st.session_state["last_prediction"]

            precautions = {
                "Fungal infection": [
                    "Keep skin dry",
                    "Use antifungal medication",
                    "Maintain good hygiene"
                ],
                "Allergy": [
                    "Avoid allergens",
                    "Use antihistamines",
                    "Consult a doctor"
                ],
                "GERD": [
                    "Avoid spicy food",
                    "Eat smaller meals",
                    "Do not lie down after eating"
                ],
                "Diabetes": [
                    "Monitor blood sugar",
                    "Exercise regularly",
                    "Maintain healthy diet"
                ],
                "Hypertension": [
                    "Reduce salt intake",
                    "Exercise regularly",
                    "Manage stress"
                ]
            }

            if disease in precautions:

                st.write(f"Suggested precautions for {disease}:")

                for item in precautions[disease]:
                    st.write(f"✅ {item}")

            else:
                st.info("General advice: Consult a healthcare professional for proper medical guidance.")

        else:
            st.warning("Please predict a disease first.")

    # Help
    elif "help" in user_input:

        st.write("You can ask questions like:")
        st.write("• What are the symptoms?")
        st.write("• What precautions should I take?")
        st.write("• Hello")

    # Default response
    else:
        st.info(
            "I can help with disease symptoms, precautions, and basic healthcare guidance."
        )

# =========================
# FOOTER
# =========================

st.markdown("---")

st.caption(
    "Disclaimer: This system is for educational purposes only and should not replace professional medical diagnosis."
)