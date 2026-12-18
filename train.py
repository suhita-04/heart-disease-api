import os
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Ensure model directory exists
os.makedirs("model", exist_ok=True)

# 1. Load dataset
df = pd.read_csv("data/heart.csv")

# Separate features and target
feature_names = [
    "age", "sex", "cp", "trestbps", "chol", "fbs",
    "restecg", "thalach", "exang", "oldpeak", "slope", "ca", "thal"
]
X = df[feature_names]
y = df["target"]

# 2. Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 3. Train classifier
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 4. Evaluate
preds = model.predict(X_test)
print(f"Test Accuracy: {accuracy_score(y_test, preds):.4f}")

# 5. Save model and metadata
artifact = {
    "model": model,
    "model_type": "RandomForestClassifier",
    "features": feature_names
}
joblib.dump(artifact, "model/heart_model.joblib")
print("Model saved successfully to model/heart_model.joblib")
