import requests
import pandas as pd
import os
from datetime import datetime

# Real API URL for Bengaluru, India
API_URL = "https://api.open-meteo.com/v1/forecast?latitude=12.9716&longitude=77.5946&current=temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m&timezone=Asia%2FKolkata"

try:
    response = requests.get(API_URL)
    response.raise_for_status() # Check for HTTP errors
    data = response.json()

    # Open-Meteo returns specific variables under the "current" key
    current = data["current"]

    # Create DataFrame with the exact keys returned by the API
    df = pd.DataFrame([{
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "temperature": current["temperature_2m"],
        "feels_like": current["apparent_temperature"],
        "humidity": current["relative_humidity_2m"],
        "windspeed": current["wind_speed_10m"],
        "weather_code": current["weather_code"]
    }])

    # Save to data folder
    os.makedirs("data", exist_ok=True)
    file_path = "data/weather_data.csv"

    # Append data: write header only if file doesn't exist
    file_exists = os.path.isfile(file_path)
    df.to_csv(file_path, mode='a', index=False, header=not file_exists)

    print(f"Weather data for Bengaluru saved successfully at {df['timestamp'][0]}!")

except Exception as e:
    print(f"An error occurred: {e}")