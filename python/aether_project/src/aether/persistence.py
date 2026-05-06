import json
import pandas as pd
from typing import List, Dict
from src.aether.sensor import SensorReading

class Persistence:
    """
    Responsible for reading and writing sensor data to/from files.
    """
    
    def __init__(self, config_storage, config_historical):
        """
        Initializes the Persistence layer with configuration paths.
        """
        self._storage_file = config_storage
        self._historical_data_file = config_historical

    def save(self, reading: SensorReading):
        data = []
        try:
            with open(self._storage_file, "r") as f:
                content = f.read().strip()
                if content:
                    data = json.loads(content)
        except FileNotFoundError:
            print("File not found")
        data.append({
            "sensor_id": reading.sensor_id,
            "readings": reading.readings,
            "timestamp": reading.timestamp.isoformat()
        })
        with open(self._storage_file, "w") as f:
            json.dump(data, f, indent=2)

    def load(self) -> List[Dict]:
        """
        Loads all sensor readings from the JSON file.
        """
        try:
            with open(self._storage_file, "r") as file:
                return json.load(file)
        except Exception as e:
            print(f"Error loading sensor readings: {e}")
            return []

    def save_historical(self, df: pd.DataFrame) -> None:
        """
        Saves the cleaned historical readings to the CSV file."""
        try:
            df.to_csv(self._historical_data_file, index=False)
        except Exception as e:
            print(f"Error saving historical data: {e}")

    def load_historical(self) -> pd.DataFrame:
        try:
            df = pd.read_csv(self._historical_data_file)
            if df.empty:
                return pd.DataFrame(columns=["sensor_id","timestamp","pm25","pm10","no2","o3"])
            return df
        except FileNotFoundError:
            return pd.DataFrame(columns=["sensor_id","timestamp","pm25","pm10","no2","o3"])