import json

import pandas as pd

COLUMNS = {
    "id": "event_id",
    "properties.type": "event_type",
    "properties.mag": "magnitude",
    "properties.magType": "magnitude_type",
    "properties.place": "place",
    "properties.time": "event_time",
    "properties.updated": "updated_at",
    "properties.status": "status",
    "properties.tsunami": "tsunami",
    "properties.sig": "significance",
    "properties.alert": "alert",
    "properties.felt": "felt_reports",
    "properties.net": "network",
    "properties.url": "url",
}


def transform():
    with open("data/raw/raw_data.json", "r", encoding="utf-8") as f:
        raw_data = json.load(f)

    df = pd.json_normalize(raw_data["features"])
    coordinates = df["geometry.coordinates"]

    df = df[list(COLUMNS)].rename(columns=COLUMNS)
    df["longitude"] = coordinates.str[0]
    df["latitude"] = coordinates.str[1]
    df["depth_km"] = coordinates.str[2]
    df["event_time"] = pd.to_datetime(df["event_time"], unit="ms", utc=True)
    df["updated_at"] = pd.to_datetime(df["updated_at"], unit="ms", utc=True)
    return df