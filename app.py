from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Any

app = FastAPI(
    title="ML Inference API",
    description="FastAPI service with request validation and standardized responses",
    version="1.0.0"
)


# Request model with validation
class PredictionRequest(BaseModel):
    age: int = Field(..., ge=1, le=100)
    income: float = Field(..., ge=0)
    experience: int = Field(..., ge=0, le=50)


# Standardized response function
def success_response(data: Any):
    return {
        "status": "success",
        "message": "Prediction completed successfully",
        "data": data
    }


# Health check endpoint
@app.get("/")
def home():
    return {
        "status": "success",
        "message": "ML Inference API is running"
    }


# ML prediction endpoint
@app.post("/predict")
def predict(request: PredictionRequest):

    try:
        # Simple dummy ML inference logic
        score = (
            request.age * 0.2
            + request.income * 0.0005
            + request.experience * 1.5
        )

        prediction = "Approved" if score >= 30 else "Not Approved"

        result = {
            "prediction": prediction,
            "score": round(score, 2)
        }

        return success_response(result)

    except Exception as e:
        return {
            "status": "error",
            "message": "Prediction failed",
            "data": None,
            "error": str(e)
        }  