from fastapi import FastAPI
import json

app=FastAPI()

models = {
    "m1": {"name": "churn_xgb", "accuracy": 0.91, "status": "active"},
    "m2": {"name": "fraud_rf", "accuracy": 0.87, "status": "staging"},
    "m3": {"name": "sentiment_bert", "accuracy": 0.94, "status": "active"},
}

@app.get("/")
def hello():
    return {"message": "ML Model Registry API"}

@app.get("/models")
def get_models():
    return models

@app.get("/models/{model_id}")
def view_model(model_id:str):
    if model_id in models:
        return models[model_id]
    return {"Model not found."}