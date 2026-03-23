import streamlit as st
import pandas as pd
import pickle
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.preprocess import preprocess_data

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_path = os.path.join(BASE_DIR, "models", "classifier.pkl")

model = pickle.load(open(model_path, "rb"))

st.title("Credit Risk Prediction App")

# Inputs
st.title("💳 Credit Risk Prediction")

with st.form("user_input_form"):

    st.subheader(" Personal Details")
    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age", 18, 100, 30)
        sex = st.selectbox("Sex", ["male", "female"])
        job = st.selectbox("Job Level", [0, 1, 2, 3])

    with col2:
        housing = st.selectbox("Housing", ["own", "rent", "free"])
        saving = st.selectbox("Saving Accounts", ["little", "moderate", "quite rich", "rich", "unknown"])
        checking = st.selectbox("Checking Account", ["little", "moderate", "rich", "unknown"])

    st.subheader("Loan Details")
    col3, col4 = st.columns(2)

    with col3:
        credit_amount = st.number_input("Credit Amount", 0)
    
    with col4:
        duration = st.number_input("Duration (months)", 1)
        purpose = st.selectbox("Purpose", ["radio/TV", "education", "furniture/equipment", "car", "business"])

    submit = st.form_submit_button("Predict Risk")

if st.button("Predict"):

    input_df = pd.DataFrame({
        "Age": [age],
        "Sex": [sex],
        "Job": [job],
        "Housing": [housing],
        "Saving accounts": [saving],
        "Checking account": [checking],
        "Credit amount": [credit_amount],
        "Duration": [duration],
        "Purpose": [purpose]
    })

    processed = preprocess_data(input_df)

    if "Risk" in processed.columns:
        processed = processed.drop("Risk", axis=1)

    pred = model.predict(processed)[0]

    if pred == 1:
        st.error("High Risk")
    else:
        st.success("Low Risk")