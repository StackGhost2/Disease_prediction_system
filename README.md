# 🩺 Disease Prediction System

## Overview
The Disease Prediction System is a machine-learning-powered healthcare application that predicts possible diseases based on symptoms selected by a user.

The project includes:

- Disease prediction using machine learning
- Symptom-to-disease analysis
- Disease-to-symptom lookup
- Interactive healthcare chatbot assistant
- Streamlit web interface

---

## Features

### 1. Disease Prediction
Users select symptoms from a predefined list and the system predicts the most likely disease using a trained machine learning model.

### 2. Disease Information Lookup
Users can select a disease and view its associated symptoms from the dataset.

### 3. Healthcare Chatbot
A simple healthcare assistant chatbot can:
- Greet users
- Display symptoms of predicted diseases
- Provide basic precautions and treatment suggestions

### 4. Machine Learning Models
The project evaluates multiple algorithms:

- Decision Tree Classifier
- Random Forest Classifier
- Gaussian Naive Bayes

The trained model is saved as:

```
model/disease_model.pkl
```

---

# Project Structure

```text
Disease_Prediction_System/
│
├── dataset/
│   ├── Training.csv
│   └── Testing.csv
│
├── model/
│   └── disease_model.pkl
│
├── notebooks/
│
├── streamlit_app/
│   └── app.py
│
├── train_model.py
├── requirements.txt
└── README.md
```

---

# Requirements

## Software

Install the following:

- Python 3.10+ (recommended)
- Git (optional)
- VS Code, PyCharm, or another Python IDE

Verify installation:

```bash
python --version
```

or

```bash
python3 --version
```

---

# Setup Instructions

## 1. Clone the Repository

```bash
git clone https://github.com/StackGhost2/Disease_prediction_system.git
cd Disease_Prediction_System
```

Or extract the ZIP file and open the project folder.

---

## 2. Create a Virtual Environment

### Windows
#### cmd
```cmd
python -m venv .venv
.venv\Scripts\activate
```
#### bash
```bash
python -m venv .venv
.venv/Scripts/activate
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
```

After activation, your terminal should show:

```text
(.venv)
```

---

## 3. Install Dependencies

Install all required packages:

```bash
pip install -r requirements.txt
```

If pip needs an upgrade:

```bash
python -m pip install --upgrade pip
```

---

# Train the Model (Optional)

A trained model already exists:

```text
model/disease_model.pkl
```

If you want to retrain it:

```bash
python train_model.py
```

The script:

1. Loads training and testing datasets
2. Trains:
   - Decision Tree
   - Random Forest
   - Naive Bayes
3. Evaluates model accuracy
4. Saves the trained model

Output:

```text
model/disease_model.pkl
```

---

# Run the Application

From the project root directory:

```bash
streamlit run streamlit_app/app.py
```

Streamlit will display something similar to:

```text
Local URL: http://localhost:8501
```

Open the URL in your browser.

---

# How to Use

## Predict a Disease

1. Open the application.
2. Select one or more symptoms.
3. Click **Predict Disease**.
4. View the predicted disease.

---

## View Symptoms for a Disease

1. Select a disease from the dropdown.
2. Click **Show Symptoms**.
3. Review the associated symptoms.

---

## Use the Chatbot

Example questions:

```text
Hello
```

```text
What are the symptoms?
```

```text
What precautions should I take?
```

The chatbot uses the most recent prediction to provide responses.

---

# Common Troubleshooting

## ModuleNotFoundError

Install dependencies again:

```bash
pip install -r requirements.txt
```

---

## Streamlit Command Not Found

Use:

```bash
python -m streamlit run streamlit_app/app.py
```

---

## Model File Not Found

Run:

```bash
python train_model.py
```

Ensure:

```text
model/disease_model.pkl
```

exists.

---

## Dataset File Not Found

Verify:

```text
dataset/Training.csv
dataset/Testing.csv
```

are present in the project.

---

# Important Notes

- This project is for educational and learning purposes.
- Predictions are generated using machine learning and should not replace professional medical advice.
- Always consult a qualified healthcare professional for diagnosis and treatment.

---

# Technology Stack

- Python
- Pandas
- NumPy
- Scikit-Learn
- Streamlit
- Matplotlib

---

# Future Improvements

Possible enhancements include:

- Better chatbot intelligence using NLP/LLMs
- Disease descriptions and severity levels
- Medicine recommendations
- User authentication
- Prediction history
- Database integration
- API support using FastAPI

---

# License

This project is intended for educational and academic use.
