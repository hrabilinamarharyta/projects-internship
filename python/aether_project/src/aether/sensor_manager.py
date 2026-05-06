import datetime
import pandas as pd
from typing import Dict,List, Optional
from src.aether.sensor import SensorInfo, SensorReading
from src.aether.persistence import Persistence
from src.aether.data_cleaning import DataCleaner

class UnauthorizedSensorError(BaseException):
    pass
class InvalidReadingError(BaseException):
    pass

class SensorManager:
    def __init__(
        self,sensors: List[SensorInfo],
        persistence: Persistence,
        thresholds: Optional[Dict[str, float]] = None
    ):
        self._sensors = {s.id: s for s in sensors}
        self._persistence = persistence
        self._thresholds = thresholds
        self._last_reading: Dict[str, SensorReading] = {}

        self._load_last_readings()

    def _load_last_readings(self):
        """
        Load the latest readings from persistence into memory.
        """
        readings = self._persistence.load()
        for r in readings:
            sr = SensorReading(
                sensor_id=r["sensor_id"],
                readings=r["readings"],
                timestamp=pd.to_datetime(r["timestamp"])
            )
            self._last_reading[sr.sensor_id] = sr

    def authorize(self, sensor_id: str) -> None:
        if sensor_id not in self._sensors:
            raise UnauthorizedSensorError(f"{sensor_id} is not authorized")

    def ingest(self, sensor_id: str, readings: Dict[str, float|None], timestamp: Optional[datetime.datetime] = None
    ) -> SensorReading:
        """
        Ingest a new sensor reading.
        """
        self.authorize(sensor_id)
        ts = timestamp or datetime.datetime.utcnow()

        reading = SensorReading(sensor_id=sensor_id, readings=readings, timestamp=ts)
        self._persistence.load()
        self._persistence.save(reading)
        self._last_reading[sensor_id] = reading
        return reading
    
    def get_thresholds(self):
        return self._thresholds
    def get_last_reading(self, sensor_id: str) -> Optional[SensorReading]:
        return self._last_reading.get(sensor_id)

    def get_last_readings_all(self) -> List[SensorReading]:
        return list(self._last_reading.values())

    def get_sensor_by_id(self, sensor_id: str) -> Optional[SensorInfo]:
        return self._sensors.get(sensor_id)
    def get_sensors(self):
        return self._sensors

    def get_all_historical_df(self) -> pd.DataFrame:
        """Return all historical readings as a cleaned DataFrame."""
        df = self._persistence.load_historical()
        df_clean= DataCleaner.clean_readings_batch(df)
        return df_clean

    def get_historical_df(self, sensor_id: str) -> List[SensorReading]:
        df = self._persistence.load_historical()

        df = DataCleaner.clean_readings_batch(df)
        df = df[df["sensor_id"] == sensor_id]

        is_valid, errors = DataCleaner.validate_readings(df)
        if not is_valid:
            raise InvalidReadingError(errors)

        return [SensorReading(
                sensor_id=row["sensor_id"],
                readings={
                    "pm25": float(row["pm25"]) if pd.notna(row["pm25"]) else None,
                    "pm10": float(row["pm10"]) if pd.notna(row["pm10"]) else None,
                    "no2": float(row["no2"]) if pd.notna(row["no2"]) else None,
                    "o3": float(row["o3"]) if pd.notna(row["o3"]) else None
                },
                timestamp=row["timestamp"],
            )
            for _, row in df.iterrows()
        ]
    def load_historical_df(self) -> pd.DataFrame:
        return self._persistence.load_historical()