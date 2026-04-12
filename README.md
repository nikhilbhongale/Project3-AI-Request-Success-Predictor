Here I stored the model and used it, instead of running the model each time.

## Problem
Predict API request success/failure based on response time.

## Tech Stack
- Python
- FastAPI
- Scikit-learn
- Pandas

## Architecture
Training → Saved Model → FastAPI → Prediction

## How to Run
pip install -r requirements.txt
uvicorn main:app --reload

## API Endpoint
GET /predict?response_time=300