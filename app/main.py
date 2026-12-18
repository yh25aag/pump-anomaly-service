
from fastapi import FastAPI
from pydantic import BaseModel, Field, ConfigDict
from app.model import predict

app = FastAPI(
    title="Pump Anomaly Detection Service",
    description="API for detecting pump sensor anomalies",
    version="1.0.0"
)


@app.get("/health")
def health():
    return {"status": "healthy"}

class SensorReading(BaseModel):
    model_config = ConfigDict(allow_inf_nan=False)

    sensor_id: str = Field(min_length=1)

    temperature_c: float = Field(ge=-273.15)
    vibration_mm_s: float = Field(ge=0)
    pressure_bar: float = Field(ge=0)

@app.post("/predict")
def predict_anomaly(reading: SensorReading):

    reading_data = reading.model_dump()

    result = predict(reading_data)

    return result