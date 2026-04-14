from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pandas as pd
import numpy as np
from typing import List, Optional
import uvicorn

app = FastAPI(title="InsureAI API", description="Insurance Claim Prediction & Fraud Detection Service")

class CustomerData(BaseModel):
    age: int
    vehicle_age: int
    premium: int
    accidents: int
    vehicle_type: str
    region: str

class PredictionResult(BaseModel):
    claimAmount: float
    riskScore: str
    fraudProbability: float
    isFraudulent: bool
    isEligible: bool
    message: Optional[str] = None
    explanation: List[dict]

@app.get("/")
def root():
    return {
        "message": "Welcome to InsureAI API. Use /api/health for status or /docs for the OpenAPI UI."
    }

@app.get("/api/health")
def health_check():
    return {"status": "ok"}

@app.post("/api/predict", response_model=PredictionResult)
def predict(data: CustomerData):
    # 0. Eligibility Check
    if data.age < 18:
        return {
            "claimAmount": 0,
            "riskScore": "High",
            "fraudProbability": 0,
            "isFraudulent": False,
            "isEligible": False,
            "message": "The age is below 18 so you are not eligible to claim the insurance.",
            "explanation": []
        }

    # Core Logic (Ported from original model.py)
    base = 2 * data.premium
    reduction = 1 - (data.vehicle_age * 0.04) - (data.accidents * 0.08)
    reduction = max(0.3, min(1, reduction))
    
    final_pred = base * reduction
    
    # Simulated ML model prediction
    ml_pred = final_pred * (1 + (np.random.random() - 0.5) * 0.1)
    prediction = (0.7 * final_pred) + (0.3 * ml_pred)
    prediction = max(prediction, 5000)
    
    # Fraud Detection Logic
    fraud_score = 0
    if data.accidents > 3: fraud_score += 0.4
    if data.premium > 40000: fraud_score += 0.2
    if data.vehicle_age < 2: fraud_score += 0.2
    if data.age < 25: fraud_score += 0.1
    
    is_fraudulent = fraud_score > 0.7
    risk_score = "Low"
    if fraud_score > 0.5 or data.accidents > 2: risk_score = "High"
    elif fraud_score > 0.2 or data.accidents > 0: risk_score = "Medium"
    
    explanation = [
        {"feature": "Accidents", "impact": data.accidents * 0.15},
        {"feature": "Vehicle Age", "impact": data.vehicle_age * 0.1},
        {"feature": "Premium", "impact": (data.premium / 50000) * 0.3},
        {"feature": "Customer Age", "impact": (data.age / 70) * 0.05},
    ]
    explanation.sort(key=lambda x: abs(x["impact"]), reverse=True)
    
    return {
        "claimAmount": round(prediction, 2),
        "riskScore": risk_score,
        "fraudProbability": round(min(0.99, fraud_score + np.random.random() * 0.1), 2),
        "isFraudulent": is_fraudulent,
        "isEligible": True,
        "explanation": explanation
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
