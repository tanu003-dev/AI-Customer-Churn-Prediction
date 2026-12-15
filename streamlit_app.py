import streamlit as st
import requests

st.title("AI Customer Churn Prediction")

st.write("Enter customer details below.")

age = st.number_input(
    "Customer Age",
    min_value=18,
    max_value=100,
    value=30
)

charges = st.number_input(
    "Monthly Charges",
    min_value=0.0,
    value=1800.0
)

tenure = st.number_input(
    "Customer Tenure (Months)",
    min_value=0,
    max_value=120,
    value=5
)

if st.button("Predict Customer Churn"):

    url = "http://127.0.0.1:8000/predict"

    data = {
        "Age": age,
        "MonthlyCharges": charges,
        "Tenure": tenure
    }

    try:
        response = requests.post(
            url,
            json=data,
            timeout=10
        )

        response.raise_for_status()

        result = response.json()

        st.success(result["result"])

    except requests.RequestException as error:
        st.error(f"API connection failed: {error}")