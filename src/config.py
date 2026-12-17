"""Project configuration: city seed data and API settings."""

import csv
from dataclasses import dataclass
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CITIES_CSV = PROJECT_ROOT / "data" / "cities.csv"

FORECAST_API_URL = "https://api.open-meteo.com/v1/forecast"
ARCHIVE_API_URL = "https://archive-api.open-meteo.com/v1/archive"

HOURLY_VARIABLES = [
    "temperature_2m",
    "apparent_temperature",
    "relative_humidity_2m",
    "precipitation",
    "precipitation_probability",
    "wind_speed_10m",
    "wind_gusts_10m",
    "weather_code",
]


@dataclass(frozen=True)
class City:
    name: str
    province: str
    latitude: float
    longitude: float
    timezone: str


def load_cities(path: Path = CITIES_CSV) -> list[City]:
    """Load the city seed data, validating coordinates are in Pakistan."""
    cities: list[City] = []
    with path.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            city = City(
                name=row["city"],
                province=row["province"],
                latitude=float(row["latitude"]),
                longitude=float(row["longitude"]),
                timezone=row["timezone"],
            )
            if not (23.0 <= city.latitude <= 37.5):
                raise ValueError(f"{city.name}: latitude out of range")
            if not (60.5 <= city.longitude <= 78.0):
                raise ValueError(f"{city.name}: longitude out of range")
            cities.append(city)
    if len({c.name for c in cities}) != len(cities):
        raise ValueError("Duplicate city names in seed data")
    return cities
