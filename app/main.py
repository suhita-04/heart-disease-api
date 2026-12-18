import joblib
import pandas as pd
from fastapi import FastAPI, HTTPException
from app.schemas import HeartDiseaseInput, PredictionResponse

app = FastAPI(
    title="Heart Disease Prediction API",
    description="FastAPI service predicting heart disease presence using a Random Forest model.",
    version="1.0.0"
)

# Load saved model artifact at startup
MODEL_PATH = "model/heart_model.joblib"
try:
    artifact = joblib.load(MODEL_PATH)
    model = artifact["model"]
    model_type = artifact["model_type"]
    feature_names = artifact["features"]
except Exception as e:
    raise RuntimeError(f"Failed to load model from {MODEL_PATH}: {e}")

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/info")
def model_info():
    return {
        "model_type": model_type,
        "features": feature_names,
        "num_features": len(feature_names)
    }

@app.post("/predict", response_model=PredictionResponse)
def predict(data: HeartDiseaseInput):
    try:
        input_df = pd.DataFrame([data.model_dump()])[feature_names]
        prediction = int(model.predict(input_df)[0])
        probability = float(model.predict_proba(input_df)[0][1])

        return PredictionResponse(
            heart_disease=bool(prediction),
            probability=round(probability, 4)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
