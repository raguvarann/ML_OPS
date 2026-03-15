import pandas as pd
import os
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

# Load data
df = pd.read_csv("data/weather_data.csv")

# Clean column names (good practice)
df.columns = df.columns.str.strip()

# Features
X = df[["windspeed", "weather_code"]]

# Target
y = df["temperature"]

# Remove missing values
df = df.dropna()

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
model = RandomForestRegressor()
model.fit(X_train, y_train)

# Evaluate
pred = model.predict(X_test)
mae = mean_absolute_error(y_test, pred)

print("MAE:", mae)

# Save model
os.makedirs("models", exist_ok=True)
joblib.dump(model, "models/weather_model.pkl")

print("Weather model saved successfully!")