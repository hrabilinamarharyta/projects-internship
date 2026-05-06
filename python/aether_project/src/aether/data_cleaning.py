import pandas as pd
from typing import Tuple, List, Dict
class DataCleaner:

    REQUIRED_COLUMNS = {"sensor_id", "timestamp", "pm25", "pm10", "no2", "o3"}
    POLLUTANTS = ["pm25", "pm10", "no2", "o3"]

    @staticmethod
    def validate_readings(df: pd.DataFrame) -> Tuple[bool, List[str]]:
        errors: List[str] = []
        if not {"sensor_id", "timestamp"}.issubset(df.columns):
            errors.append("Missing required columns: 'sensor_id' or 'timestamp'")

        for col in DataCleaner.POLLUTANTS:
            if col not in df.columns:
                df[col] = pd.NA

        for col in DataCleaner.POLLUTANTS:
            df[col] = pd.to_numeric(df[col], errors="coerce")
            
        if df["sensor_id"].isna().any():
            errors.append("sensor_id contains null values")

        if "timestamp" in df.columns:
            try:
                pd.to_datetime(df["timestamp"])
            except Exception:
                errors.append("Invalid timestamp format")

        return len(errors) == 0, errors

    @staticmethod
    def clean_readings_batch(df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()
        # before = len(df)
        df = df.dropna(subset=["sensor_id", "timestamp"])
        df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
        df = df.dropna(subset=["timestamp"])

        for col in DataCleaner.POLLUTANTS:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors="coerce")
                df.loc[df[col] < 0, col] = pd.NA
        if "pm25" in df.columns:
            df = df[df["pm25"] <= 500]
        # after = len(df)
        return df

    @staticmethod
    def aggregate_by_sensor(df: pd.DataFrame) -> pd.DataFrame:
        aggregated = df.groupby("sensor_id").agg(
            pm25_mean=("pm25", "mean"),
            pm10_mean=("pm10", "mean"),
            no2_mean=("no2", "mean"),
            o3_mean=("o3", "mean")
        )
        aggregated = aggregated.div(aggregated.sum(axis=1), axis=0) * 100
        return aggregated

    @staticmethod
    def filter_by_threshold(df: pd.DataFrame, thresholds: Dict[str, float]) -> pd.DataFrame:
        mask = pd.Series(False, index=df.index)
        for pollutant, limit in thresholds.items():
            if pollutant in df.columns:
                mask |= df[pollutant] > limit
        return df[mask]
    
    @staticmethod
    def calculate_statistics(df: pd.DataFrame) -> pd.DataFrame:
        pollutants = DataCleaner.POLLUTANTS
        return pd.DataFrame({
            "mean": df[pollutants].mean(),
            "median": df[pollutants].median(),
            "min": df[pollutants].min(),
            "max": df[pollutants].max(),
            "std": df[pollutants].std()
        })