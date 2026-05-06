from fastapi import FastAPI, HTTPException, status, Depends
from typing import Annotated
from src.aether.data_cleaning import DataCleaner
import pandas as pd
from fastapi.responses import HTMLResponse
from src.aether.models import IngestRequest, IngestResponse, StatusResponse
from src.aether.sensor_manager import SensorManager, UnauthorizedSensorError,  InvalidReadingError
# import plotly.express as px
from src.aether.temporal_visualization import TemporalVisualizer,MapVisualizer
from src.aether.dependencies import initialize_services,get_temporal_visualizer,get_visualizer,get_sensor_manager,get_start_time
# from contextlib import asynccontextmanager
import time
from datetime import datetime
import os


app = FastAPI()

@app.on_event("startup")
def startup_event():
    config_path = os.getenv("SERVER_CONFIG_PATH")
    sensors_path = os.getenv("SENSORS_CONFIG_PATH")
    initialize_services(config_path, sensors_path)
    # initialize_services('config/server_config.json', "config/sensors.json")

@app.get("/")
def welcome_page():
    page = """<html>
    <head>Welcome page</head>
    <body>
    <h1>All avaliable endpoints</h1>
    <ul>
    <li><a href="/docs#/default/ingest_reading_ingest_post">POST /ingest - Data Ingestion</a></li>
    <li><a href="/map">GET /map - Real-Time Dashboard</a></li>
    <li><a href="/status">GET /status - System Health</a></li>
    <li><a href="/history/{sensor_id}">GET /history/{sensor_id} - Time Series Chart</a></li>
    <li><a href="/distribution/{year}/{month}">GET /distribution/{year}/{month} - Province Distribution</a></li>
    <li><a href="/docs">GET /docs - API Documentation</a></li>
    </ul>
    </body>
    </html>"""
    return HTMLResponse(content=page)

@app.post("/ingest")
def ingest_reading(
    request: IngestRequest,
    sensor_manager: Annotated[SensorManager, Depends(get_sensor_manager)]
):
    df = pd.DataFrame([{
        "sensor_id": request.sensor_id,
        "timestamp": datetime.utcnow(),
        **request.readings
    }])

    valid, errors = DataCleaner.validate_readings(df)
    if not valid:
        raise HTTPException(400, detail=errors)
    try:
        reading = sensor_manager.ingest(
            sensor_id=request.sensor_id,
            readings=request.readings
        )
    except UnauthorizedSensorError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(e)
        )
    except InvalidReadingError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

    return IngestResponse(
        status="success",
        message="Reading ingested successfully",
        sensor_id=reading.sensor_id,
        timestamp=reading.timestamp.isoformat()
    )

@app.get("/map", response_class=HTMLResponse)
def get_map(
    visualizer: Annotated[MapVisualizer, Depends(get_visualizer)],
    sensor_manager: Annotated[SensorManager, Depends(get_sensor_manager)]
):
    sensors = sensor_manager.get_sensors()
    last_readings = {r.sensor_id: r for r in sensor_manager.get_last_readings_all()}

    data = []
    for sensor_id, sensor in sensors.items():
        reading = last_readings.get(sensor_id)
        pm25 = reading.readings.get("pm25") if reading else None

        if pm25 is None:
            color = "gray"
        elif pm25 <= sensor_manager.get_thresholds()["pm25_safe"]:
            color = "green"
        elif pm25 <= sensor_manager.get_thresholds()["pm25_moderate"]:
            color = "yellow"
        elif pm25 <= sensor_manager.get_thresholds()["pm25_danger"]:
            color = "orange"
        else:
            color = "red"

        data.append({
            "sensor_id": sensor.id,
            "lat": sensor.latitude,
            "lon": sensor.longitude,
            "pm25": pm25,
            "color": color,
            "location": sensor.location
        })

    return visualizer.create_map(data)

@app.get("/status")
def system_statistics(sensor_manager: Annotated[SensorManager, Depends(get_sensor_manager)]):
    readings = sensor_manager.get_last_readings_all()
    uptime_seconds = int(time.time() - get_start_time())

    if readings:
        status = "healthy"
    else:
        status = "degraded"
    last_update = max(
        (r.timestamp for r in readings),
        default=None
    )

    return StatusResponse(
        status=status,
        uptime_seconds=uptime_seconds,
        active_sensors=len(readings),
        total_readings=len(readings),
        last_update=last_update
    )

@app.get("/history/{sensor_id}",
    response_class=HTMLResponse)
def time_series_chart(sensor_id: str,visualizer: Annotated[TemporalVisualizer, Depends(get_temporal_visualizer)],
    sensor_manager: Annotated[SensorManager, Depends(get_sensor_manager)]
):
    try:
        readings = sensor_manager.get_historical_df(sensor_id)
        df = pd.DataFrame([{
            'sensor_id': r.sensor_id,
            'timestamp': r.timestamp,
            **r.readings
        } for r in readings])
        
        df = DataCleaner.clean_readings_batch(df)
        return visualizer.create_time_series(
            df=df,
            sensor_id=sensor_id,
            title=f"Sensor {sensor_id} History"
        )
    except UnauthorizedSensorError as e:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(e)
        )
    except InvalidReadingError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )

@app.get("/distribution/{year}/{month}", response_class=HTMLResponse)
def province_distribution(year: int, month: int,
                          visualizer: Annotated[TemporalVisualizer, Depends(get_temporal_visualizer)],
                          sensor_manager: Annotated[SensorManager, Depends(get_sensor_manager)]):

    if month < 1 or month > 12:
        raise HTTPException(status_code=400, detail="Month must be between 1 and 12")

    df = sensor_manager.get_all_historical_df()
    if df.empty:
        raise HTTPException(status_code=404, detail="No historical data found")

    df = DataCleaner.clean_readings_batch(df)
    sensor_province_map = {s.id: s.metadata.get("province") for s in sensor_manager.get_sensors().values()}
    df["province"] = df["sensor_id"].map(sensor_province_map)
    df = df.dropna(subset=["province"])
    
    if df.empty:
        raise HTTPException(status_code=404, detail=f"No readings found for {year}-{month:02d}")
    return visualizer.create_distribution_chart(df, sensor_manager.get_thresholds(), year, month)