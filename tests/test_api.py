
from fastapi.testclient import TestClient
from app.main import app

import json
from pathlib import Path
import pytest

BASE_DIR = Path(__file__).resolve().parent.parent

REFERENCE_FILE = BASE_DIR / "reference_examples.json"

with open(REFERENCE_FILE, "r") as file:
    REFERENCE_EXAMPLES = json.load(file)

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_predict_valid_reading():
    payload = {
        "sensor_id": "P-101",
        "temperature_c": 44.0,
        "vibration_mm_s": 2.4,
        "pressure_bar": 6.1
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 200

    result = response.json()

    assert result["sensor_id"] == "P-101"
    assert result["anomaly"] is False
    assert result["score"] == 0.0278


def test_missing_sensor_field():
    payload = {
        "sensor_id": "P-101",
        "temperature_c": 44.0,
        "pressure_bar": 6.1
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422


def test_invalid_temperature():
    payload = {
        "sensor_id": "P-101",
        "temperature_c": "hello",
        "vibration_mm_s": 2.4,
        "pressure_bar": 6.1
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422


def test_empty_sensor_id():
    payload = {
        "sensor_id": "",
        "temperature_c": 44.0,
        "vibration_mm_s": 2.4,
        "pressure_bar": 6.1
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422


@pytest.mark.parametrize(
    "example",
    REFERENCE_EXAMPLES,
    ids=lambda example: example["input"]["sensor_id"]
)
def test_reference_predictions(example):

    payload = example["input"]
    expected = example["expected"]

    response = client.post("/predict", json=payload)

    assert response.status_code == 200

    actual = response.json()

    assert actual["sensor_id"] == expected["sensor_id"]
    assert actual["anomaly"] == expected["anomaly"]
    assert actual["score"] == pytest.approx(
        expected["score"],
        abs=0.0001
    )


def test_negative_vibration():
    payload = {
        "sensor_id": "P-101",
        "temperature_c": 44.0,
        "vibration_mm_s": -2.4,
        "pressure_bar": 6.1
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422


def test_negative_pressure():
    payload = {
        "sensor_id": "P-101",
        "temperature_c": 44.0,
        "vibration_mm_s": 2.4,
        "pressure_bar": -6.1
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422


def test_temperature_below_absolute_zero():
    payload = {
        "sensor_id": "P-101",
        "temperature_c": -300.0,
        "vibration_mm_s": 2.4,
        "pressure_bar": 6.1
    }

    response = client.post("/predict", json=payload)

    assert response.status_code == 422
