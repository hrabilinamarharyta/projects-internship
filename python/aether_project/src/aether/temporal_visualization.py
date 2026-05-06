import pandas as pd
import plotly.express as px
from typing import Dict
class TemporalVisualizer:
    def create_time_series(self, df: pd.DataFrame, sensor_id: str, title: str):
        for col in ["pm25", "pm10", "no2", "o3"]:
            if col not in df.columns:
                df[col] = pd.NA

        sensor_df = df[df["sensor_id"] == sensor_id].copy()
        sensor_df["timestamp"] = pd.to_datetime(sensor_df["timestamp"])
        melted = sensor_df.melt(
            id_vars="timestamp",
            value_vars=["pm25", "pm10", "no2", "o3"],
            var_name="pollutant",
            value_name="value"
        )

        fig = px.line(melted,
            x="timestamp",
            y="value",
            color="pollutant",
            title=title,
            color_discrete_map={
                "pm25": "red",
                "pm10": "orange",
                "no2": "blue",
                "o3": "green"
            },
        )

        fig.update_layout(
            hovermode="x unified",
            xaxis={"rangeslider": {"visible": True}},
            yaxis_title="Concentration (µg/m³)",
            legend_title="Pollutant"
        )

        return fig.to_html(include_plotlyjs="cdn", full_html=True)
        
    def create_distribution_chart(self, df: pd.DataFrame, thresholds: Dict, year: int, month: int):
        df = df[(df["timestamp"].dt.year == year) & (df["timestamp"].dt.month == month)]
        if df.empty:
            return "<p>No data available for this period</p>"

        df = df.dropna(subset=["pm25", "province"])

        bins = [float('-inf'),thresholds["pm25_safe"],thresholds["pm25_moderate"],thresholds["pm25_danger"],float('inf')]

        labels = ["Safe", "Moderate", "Unhealthy", "Dangerous"]

        df["category"] = pd.cut(df["pm25"], bins=bins, labels=labels)
        grouped = df.groupby(["province", "category"]).size().reset_index(name="count")
        province_totals = grouped.groupby("province")["count"].transform("sum")
        grouped["percent"] = grouped["count"] / province_totals * 100

        fig = px.bar(
            grouped,
            x="province",
            y="percent",
            color="category",
            text="percent",
            color_discrete_map={
                "Safe": "#2ecc71",
                "Moderate": "#f1c40f",
                "Unhealthy": "#e67e22",
                "Dangerous": "#e74c3c"
            },
            title=f"Air Quality Distribution for {year}-{month:02d}"
        )

        fig.update_layout(
            barmode="stack",
            yaxis=dict(range=[0, 100], title="Percentage"),
            xaxis_title="Province",
            legend_title="Air Quality"
        )

        fig.update_traces(texttemplate="%{text:.1f}%", textposition="inside")

        return fig.to_html(include_plotlyjs="cdn", full_html=True)

class MapVisualizer:
    def __init__(self, configs: dict):
        self.default_zoom = configs.get("default_zoom", 7)
        self.map_style = configs.get("map_style", "carto-positron")

    def create_map(self, sensors_data: list[dict]):
        df = pd.DataFrame(sensors_data)

        fig = px.scatter_map(df,
            lat="lat",
            lon="lon",
            hover_name="location",
            hover_data=["sensor_id", "pm25"],
            color="color",
            color_discrete_map={
                "green": "green",
                "yellow": "yellow",
                "orange": "orange",
                "red": "red",
                "gray": "gray"
            },
            zoom=self.default_zoom,
            map_style=self.map_style,
            size_max=15
        )

        return fig.to_html(include_plotlyjs='cdn', full_html=True)
