import pandas as pd
from sklearn.linear_model import LogisticRegression
import joblib

df = pd.read_csv("data/api_logs.csv")

df["status"] = df["status"].map({"success": 0, "fail": 1})

X = df[["response_time"]]    
y = df["status"]             

model = LogisticRegression() 
model.fit(X, y)   

joblib.dump(model, "model.pkl")