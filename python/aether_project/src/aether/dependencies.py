from src.aether.sensor_manager import SensorManager, SensorInfo
from src.aether.temporal_visualization import TemporalVisualizer,MapVisualizer
from src.aether.persistence import Persistence
import json
import re
from typing import List
from src.aether.data_cleaning import DataCleaner
import time

_sensor_manager: SensorManager | None = None
_visualizer: MapVisualizer | None = None
_temporal_visualizer: TemporalVisualizer | None = None
_start_time: float | None = None
WKT_POINT_PATTERN = re.compile(
    r"POINT\s*\(\s*(?P<lon>-?\d+\.?\d*)\s+(?P<lat>-?\d+\.?\d*)\s*\)",
    re.IGNORECASE,
)
def parse_wkt_point(wkt: str):
    """
    Parse WKT POINT(lon lat) using regex and return (lon, lat) as floats
    """
    match = re.match(WKT_POINT_PATTERN, wkt.strip())
    if not match:
        return None
    
    lon = float(match.group("lon"))
    lat = float(match.group("lat"))
    if not (-180 <= lon <= 180) or not (-90 <= lat <= 90):
        return None

    return lon, lat

def initialize_services(config_path: str, sensors_path: str) -> None:
    """
    Initialize all services: SensorManager, Persistence, Visualizers
    """
    global _sensor_manager, _visualizer, _temporal_visualizer, _start_time
    if _sensor_manager is not None:
        return
    try:
        with open(config_path, "r") as f:
            config = json.load(f)
    except FileNotFoundError:
        print(f"Config file missing: {config_path}")
    _start_time = time.time()
    persistence = Persistence(config["storage_file"], config["historical_data_file"])

    try:
        with open(sensors_path, "r") as f:
            sensors_data = json.load(f)
    except FileNotFoundError:
        print(f"Sensors file missing: {sensors_path}")
    
    sensors: List[SensorInfo] = []
    for s in sensors_data:
        parsed = parse_wkt_point(s.get("location", ""))
        if not parsed:
            continue
        lon, lat = parsed

        sensors.append(
            SensorInfo(
                id=s["id"],
                location=s["location"],
                latitude=lat,
                longitude=lon,
                metadata=s.get("metadata", {})
            )
        )
    df = persistence.load_historical()
    rows_before = len(df)
    df_clean = DataCleaner.clean_readings_batch(df)
    rows_after = len(df_clean)

    print(
        f"Historical data loaded: {rows_before}, "
        f"dropped: {rows_before - rows_after}, "
        f"cleaned: {(rows_before - rows_after)/rows_before:.2%}"
    )
    persistence.save_historical(df_clean)
    _sensor_manager = SensorManager(sensors=sensors, persistence=persistence, thresholds=config.get("thresholds"))
    _visualizer  = MapVisualizer(config.get("map_config"))
    _temporal_visualizer = TemporalVisualizer()

def get_sensor_manager() -> SensorManager:
    if _sensor_manager is None:
        raise RuntimeError("SensorManager is not initialized")
    return _sensor_manager

def get_visualizer() -> MapVisualizer:
    if _visualizer is None:
        raise RuntimeError("MapVisualizer is not initialized")
    return _visualizer

def get_temporal_visualizer() -> TemporalVisualizer:
    if _temporal_visualizer is None:
        raise RuntimeError("TemporalVisualizer is not initialized")
    return _temporal_visualizer
def get_start_time() -> float:
    if _start_time is None:
        raise RuntimeError("TemporalVisualizer is not initialized")
    return _start_time

def reset_services():
    global _sensor_manager, _visualizer, _temporal_visualizer, _start_time
    _sensor_manager = None
    _visualizer = None
    _temporal_visualizer = None
    _start_time = None