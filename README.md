# Pump Anomaly Detection Service

## A lightweight REST API built with Python and FastAPI that exposes a machine learning model for detecting abnormal behaviour in industrial pumps using sensor readings.

The service accepts one sensor reading at a time and returns an anomaly prediction, including a prediction score.

## Technology Stack
Python 3.10+
FastAPI – REST API framework
Pydantic – request validation
Uvicorn – ASGI server
Pytest – automated testing

## Setup and Installation Prerequisites Python 3.10 or later pip Clone the repository
bash
git clone https://github.com/yh25aag/pump-anomaly-service.git
cd pump-anomaly-service

## Create a virtual environment
macOS/Linux:
python3 -m venv venv
source venv/bin/activate

Windows:
python -m venv venv
venv\Scripts\activate

## Install dependencies
pip install -r requirements.txt

## Running the Service
Start the API using:
uvicorn app.main:app --reload

The service runs at: http://127.0.0.1:8000

Interactive API documentation: http://127.0.0.1:8000/docs

## API Endpoints
GET /health -- Checks whether the service is running.

Example response:

json
{
  "status": "healthy"
}

POST /predict -- Accepts one sensor reading as JSON.

Example request:

json
{
  "sensor_id": "P-101",
  "temperature_c": 44.0,
  "vibration_mm_s": 2.4,
  "pressure_bar": 6.1
}


Example response:

json
{
  "sensor_id": "P-101",
  "anomaly": false,
  "score": 0.0278
}


## Input Validation

Pydantic validates incoming requests before they reach the prediction function.

The service rejects:

Missing required fields.
Incorrect data types.
Empty sensor IDs.
Temperature values below absolute zero.
Negative vibration values.
Negative pressure values.
Non-finite numerical values.

Invalid requests return HTTP 422 with validation details.

##  Running Tests
Run the automated test suite:
python -m pytest tests/ -v

The tests cover:
Health endpoint behaviour.
Valid prediction requests.
All eight supplied reference examples.
Missing and invalid input fields.
Physically impossible sensor values.

## Changes to the Original Model
The original handover included anomaly_model.py, model_params.json and reference_examples.json.
The prediction logic was adapted into app/model.py.

The following changes were made:

Feature ordering: The original model hardcoded feature extraction in an order that differed from the feature order in model_params.json. Feature extraction was changed to use the configured feature list, ensuring each feature is matched with its corresponding model parameters.

Configuration loading: The original implementation used an absolute file path specific to the ML Engineer's machine. This was replaced with a project-relative path using pathlib.

Console output: The direct prediction score print statement was removed. Predictions are returned through the API response instead.

Score formatting: Prediction scores are rounded to four decimal places to match the supplied reference examples.

## Assumptions and Questions for Sam
Assumptions:
The feature ordering in model_params.json represents the intended feature-to-weight mapping.
Pressure is treated as gauge pressure.
Temperature cannot be below absolute zero.
Vibration and pressure values must be non-negative.
No equipment-specific maximum sensor limits were supplied.
The prediction score is returned to four decimal places to match the reference examples.

Questions for Sam:
Can you confirm that the feature ordering in model_params.json is the intended mapping between sensor features and model weights?
What are the valid operating ranges for temperature, vibration and pressure?
Should the API return the full prediction score or a rounded score?
Is the threshold of 0.5 fixed, or should it be configurable?
How should future model versions and parameter updates be managed?