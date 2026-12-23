from typing import Optional
from fastapi import FastAPI, HTTPException, Path, Query

app = FastAPI()

models = {
    "m1": {"name": "churn_xgb", "accuracy": 0.91, "status": "active"},
    "m2": {"name": "fraud_rf", "accuracy": 0.87, "status": "staging"},
    "m3": {"name": "sentiment_bert", "accuracy": 0.94, "status": "active"},
}


# 1. QUERY PARAMETERS (not in the URL path)
# Example calls:
#   GET /models                          -> all models
#   GET /models?status=active            -> only active
#   GET /models?status=active&min_acc=0.92 -> active AND accuracy >= 0.92
@app.get("/models")
def list_models(
    status: Optional[str] = Query(default=None, description="Filter by status"),
    min_acc: float = Query(default=0.0, ge=0.0, le=1.0, description="Minimum accuracy"),
):
    result = {}
    for model_id, info in models.items():
        if status is not None and info["status"] != status:
            continue
        if info["accuracy"] < min_acc:
            continue
        result[model_id] = info
    return result



# 2. STATIC ROUTE (must be ABOVE /models/{model_id}!)
# Example call: GET /models/best
@app.get("/models/best")
def get_best_model():
    best_id = max(models, key=lambda k: models[k]["accuracy"])
    return {best_id: models[best_id]}


# 3. PATH PARAMETER (inside { } in the URL path)
# Example call: GET /models/m1
@app.get("/models/{model_id}")
def get_model(
    model_id: str = Path(..., description="The ID of the model", examples=["m1"])
):
    if model_id not in models:
        raise HTTPException(status_code=404, detail="Model not found")
    return models[model_id]


# 4. PATH + QUERY COMBINED
# Example call: GET /models/m1/check?threshold=0.9
@app.get("/models/{model_id}/check")
def check_model(
    model_id: str,
    threshold: float = Query(default=0.85, ge=0.0, le=1.0),
):
    if model_id not in models:
        raise HTTPException(status_code=404, detail="Model not found")
    acc = models[model_id]["accuracy"]
    return {
        "model_id": model_id,
        "accuracy": acc,
        "passed": acc >= threshold,
    }