from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI()

# Load trained model
model = joblib.load("askmynotes_classifier.pkl")

# Request schema
class QuestionRequest(BaseModel):
    question: str

# Home route
@app.get("/")
def home():
    return {"message": "AskMyNotes Classifier API Running"}

# Prediction route
@app.post("/predict")
def predict(data: QuestionRequest):
    prediction = model.predict([data.question])[0]

    return {
        "question": data.question,
        "predicted_category": prediction
    }