from pydantic import BaseModel, Field

class HeartDiseaseInput(BaseModel):
    age: int = Field(..., example=52, description="Age in years")
    sex: int = Field(..., ge=0, le=1, example=1, description="Sex (1 = male; 0 = female)")
    cp: int = Field(..., ge=0, le=3, example=0, description="Chest pain type (0-3)")
    trestbps: int = Field(..., example=125, description="Resting blood pressure (mm Hg)")
    chol: int = Field(..., example=212, description="Serum cholesterol (mg/dl)")
    fbs: int = Field(..., ge=0, le=1, example=0, description="Fasting blood sugar > 120 mg/dl (1 = true; 0 = false)")
    restecg: int = Field(..., ge=0, le=2, example=1, description="Resting electrocardiographic results (0-2)")
    thalach: int = Field(..., example=168, description="Maximum heart rate achieved")
    exang: int = Field(..., ge=0, le=1, example=0, description="Exercise induced angina (1 = yes; 0 = no)")
    oldpeak: float = Field(..., example=1.0, description="ST depression induced by exercise")
    slope: int = Field(..., ge=0, le=2, example=2, description="Slope of peak exercise ST segment (0-2)")
    ca: int = Field(..., ge=0, le=4, example=2, description="Number of major vessels colored by fluoroscopy (0-4)")
    thal: int = Field(..., ge=0, le=3, example=3, description="Thalassemia (0-3)")

class PredictionResponse(BaseModel):
    heart_disease: bool
    probability: float
