# Import libraries

import pandas as pd

# Machine learning models

from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import GaussianNB

# Evaluation

from sklearn.metrics import accuracy_score

# =========================
# LOAD DATASETS
# =========================

train_df = pd.read_csv("dataset/Training.csv")
test_df = pd.read_csv("dataset/Testing.csv")

# Remove unwanted empty columns if they exist

train_df = train_df.loc[:, ~train_df.columns.str.contains('^Unnamed')]
test_df = test_df.loc[:, ~test_df.columns.str.contains('^Unnamed')]


# =========================
# FEATURES AND LABELS
# =========================

# X = symptoms
X_train = train_df.drop("prognosis", axis=1)

# y = disease
y_train = train_df["prognosis"]

# Testing data
X_test = test_df.drop("prognosis", axis=1)
y_test = test_df["prognosis"]

# =========================
# DISPLAY DATA INFO
# =========================

print("Training Features Shape:", X_train.shape)
print("Testing Features Shape:", X_test.shape)

print("\nDiseases:")
print(y_train.unique())

# =========================
# DECISION TREE MODEL
# =========================

decision_model = DecisionTreeClassifier()

# Train model
decision_model.fit(X_train, y_train)

# Make predictions
decision_predictions = decision_model.predict(X_test)

# Accuracy
decision_accuracy = accuracy_score(y_test, decision_predictions)

print("\nDecision Tree Accuracy:")
print(decision_accuracy)

# =========================
# RANDOM FOREST MODEL
# =========================

random_model = RandomForestClassifier()

# Train model
random_model.fit(X_train, y_train)

# Predictions
random_predictions = random_model.predict(X_test)

# Accuracy
random_accuracy = accuracy_score(y_test, random_predictions)

print("\nRandom Forest Accuracy:")
print(random_accuracy)

# =========================
# NAIVE BAYES MODEL
# =========================

naive_model = GaussianNB()

# Train model
naive_model.fit(X_train, y_train)

# Predictions
naive_predictions = naive_model.predict(X_test)

# Accuracy
naive_accuracy = accuracy_score(y_test, naive_predictions)

print("\nNaive Bayes Accuracy:")
print(naive_accuracy)

# =========================
# SAVE BEST MODEL
# =========================

import pickle

# Save Naive Bayes model

with open("model/disease_model.pkl", "wb") as file:
    pickle.dump(naive_model, file)

print("\nNaive Bayes model saved successfully!")