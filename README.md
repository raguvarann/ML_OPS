# Weather MLOps Project

This is a Machine Learning Operations project that demonstrates end-to-end ML pipeline for weather temperature prediction, including data fetching, model training, experiment tracking with MLflow, and model deployment using FastAPI.

## Features

- Weather data fetching from Open-Meteo API
- Model training with scikit-learn (Random Forest Regressor)
- Experiment tracking with MLflow
- REST API for temperature predictions using FastAPI
- Containerized deployment with Docker

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd ML_Ops
   ```

2. Create a virtual environment:
   ```
   python -m venv .venv
   ```

3. Activate the virtual environment:
   - On Windows: `.venv\Scripts\activate`
   - On macOS/Linux: `source .venv/bin/activate`

4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

### Fetching Weather Data

Run the data fetching script to get current weather data for Bengaluru:

```
python src/fetch_weather.py
```

This will fetch weather data from the Open-Meteo API and append it to `data/weather_data.csv`.

### Training the Model

Run the training script to train a Random Forest Regressor on the weather data and log experiments to MLflow:

```
python src/train_weather.py
```

This will:
- Load the weather data from `data/weather_data.csv`
- Train a model using windspeed and weather_code as features to predict temperature
- Log MAE metric to MLflow
- Save the model to the `models/` directory

### Running the API

Start the FastAPI server:

```
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.

- GET `/`: Health check
- POST `/predict`: Predict temperature based on windspeed and weather_code

Example prediction request:

```json
{
  "windspeed": 5.0,
  "weather_code": 1
}
```

#### API Testing

You can test the API using Swagger UI at: http://127.0.0.1:8000/docs

### Docker Deployment

Build and run the application using Docker:

```bash
# Build the image
docker build -t weather-mlops-app .

# Run the container
docker run -p 8000:8000 weather-mlops-app
```

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   └── main.py          # FastAPI application
├── data/
│   └── weather_data.csv # Weather dataset
├── models/
│   └── weather_model.pkl # Trained model
├── mlruns/              # MLflow experiment logs
├── src/
│   ├── fetch_weather.py # Weather data fetching script
│   └── train_weather.py # Model training script
├── Dockerfile           # Docker configuration
├── requirements.txt     # Python dependencies
└── README.md            # This file
```

## Technologies Used

- **Python**: Programming language
- **scikit-learn**: Machine learning library
- **MLflow**: Experiment tracking
- **FastAPI**: Web framework for API
- **Uvicorn**: ASGI server
- **Pandas & NumPy**: Data manipulation
- **Joblib**: Model serialization
- **Requests**: HTTP library for API calls
- **Docker**: Containerization

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests (if any)
5. Submit a pull request
