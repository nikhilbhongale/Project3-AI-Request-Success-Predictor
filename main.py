from fastapi import FastAPI, Query
import joblib
import pandas as pd

app = FastAPI()

model = joblib.load("model.pkl")

@app.get("/")
def initiate():
    return "You can now predict if your request fails or not based on the request time"

@app.get("/predict")
def predict(response_time: int = Query(..., description="Find the request success prediction")):
    input_data = pd.DataFrame([[response_time]], columns=["response_time"])
    prediction = model.predict(input_data)
    result = "Fail" if prediction[0] == 1 else "Success"
    return{
        "response_time": response_time,
        "prediction": result
    }
