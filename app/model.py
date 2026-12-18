
import json
import math
from pathlib import Path


# Find the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Locate the model parameters
PARAMS_PATH = BASE_DIR / "model_params.json"


# Load model parameters
with open(PARAMS_PATH, "r") as file:
    PARAMS = json.load(file)


def predict(reading: dict) -> dict:

    # Get features in the exact order defined in model_params.json
    features = PARAMS["features"]

    # Extract sensor values
    x = [reading[feature] for feature in features]

    # Start with model bias
    z = PARAMS["bias"]

    # Standardise each feature and apply its weight
    for i, value in enumerate(x):

        scaled = (
            value - PARAMS["means"][i]
        ) / PARAMS["stds"][i]

        z += PARAMS["weights"][i] * scaled

    # Apply sigmoid function
    score = 1 / (1 + math.exp(-z))

    # Compare score against threshold
    anomaly = score > PARAMS["threshold"]

    return {
        "sensor_id": reading["sensor_id"],
        "anomaly": anomaly,
        "score": round(score, 4)
    }
