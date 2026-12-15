from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

app = FastAPI(title="Customer Churn Prediction API")

model = joblib.load("customer_churn_model.pkl")


class Customer(BaseModel):
    Age: int
    MonthlyCharges: float
    Tenure: int


@app.get("/")
def home():
    return {"message": "Customer AI API is running"}


@app.post("/predict")
def predict(customer: Customer):

    data = pd.DataFrame([{
        "Age": customer.Age,
        "MonthlyCharges": customer.MonthlyCharges,
        "Tenure": customer.Tenure
    }])

    prediction = int(model.predict(data)[0])

    return {
        "prediction": prediction,
        "result": (
            "Customer may churn"
            if prediction == 1
            else "Customer is likely to stay"
        )
    }