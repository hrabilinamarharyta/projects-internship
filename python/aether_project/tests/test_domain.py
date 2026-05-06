from datetime import datetime
from src.aether.sensor import SensorReading

def test_sensor_reading_to_dict():
    sensor_id = "sensor_amsterdam_001"
    readings = {"pm25": 45.0, "pm10": 60.0}
    timestamp = datetime(2024, 1, 15, 12, 0, 0)
    
    sensor_reading = SensorReading(sensor_id, readings, timestamp)
    
    result = sensor_reading.to_dict()

    assert result == {
        "sensor_id": "sensor_amsterdam_001",
        "readings": {"pm25": 45.0, "pm10": 60.0},
        "timestamp": timestamp
    }
