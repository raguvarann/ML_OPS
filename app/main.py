from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI()

# Load weather model
model = joblib.load("models/weather_model.pkl")


# Define request schema
class WeatherInput(BaseModel):
    windspeed: float
    weather_code: int


@app.get("/")
def home():
    return {"message": "Weather MLOps Model is Running"}


@app.post("/predict")
def predict(input: WeatherInput):

    data = np.array([[input.windspeed, input.weather_code]])
    prediction = model.predict(data)

    return {"predicted_temperature": float(prediction[0])}