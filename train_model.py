import joblib
import sklearn
import sys

print("Python version:", sys.version)
print("Joblib version:", joblib.__version__)
print("Scikit-learn version:", sklearn.__version__)

try:
    model = joblib.load("customer_churn_model.pkl")
    print("Model loaded successfully!")
    print(type(model))

except Exception as e:
    print("Model loading failed:", repr(e))