from typing import Dict
from datetime import datetime
class SensorReading:
    def __init__(self, 
                 sensor_id: str,  
                 readings: Dict[str, float | None],
                 timestamp: datetime):
        
        self.sensor_id = sensor_id
        self.timestamp = timestamp
        self.readings = readings

    def to_dict(self):
        return {
            'sensor_id': self.sensor_id,
            'readings': self.readings,
            'timestamp': self.timestamp
        }

class SensorInfo:
    def __init__(self, 
                 id: str,
                 location: str,
                 latitude: float,
                 longitude: float,
                 metadata: dict):
        
        self.id = id
        self.location = location
        self.latitude = latitude
        self.longitude = longitude
        self.metadata = metadata
        self.last_reading = None
        self.last_update = None
