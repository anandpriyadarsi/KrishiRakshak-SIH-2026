"""Live geocoding and weather retrieval using Open-Meteo."""

from __future__ import annotations

import json
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"


class WeatherClient:
    def __init__(self, timeout_seconds: float = 5.0) -> None:
        self.timeout_seconds = timeout_seconds

    def _get_json(self, base_url: str, parameters: dict[str, Any]) -> dict[str, Any]:
        url = f"{base_url}?{urlencode(parameters)}"
        request = Request(
            url,
            headers={
                "Accept": "application/json",
                "User-Agent": "KrishiRakshak-SIH-Prototype/1.0",
            },
        )
        with urlopen(request, timeout=self.timeout_seconds) as response:
            return json.loads(response.read().decode("utf-8"))

    @staticmethod
    def _coordinate(value: Any, minimum: float, maximum: float) -> float | None:
        if value in (None, ""):
            return None
        number = float(value)
        if not minimum <= number <= maximum:
            raise ValueError(f"Coordinate must be between {minimum} and {maximum}.")
        return number

    def _geocode(self, location: str) -> tuple[float, float, str]:
        data = self._get_json(
            GEOCODING_URL,
            {
                "name": location,
                "count": 1,
                "language": "en",
                "format": "json",
                "countryCode": "IN",
            },
        )
        results = data.get("results") or []
        if not results:
            raise ValueError(
                "Location was not found. Enter a nearby town, district, or PIN code."
            )
        match = results[0]
        label_parts = [match.get("name"), match.get("admin1"), match.get("country")]
        label = ", ".join(str(item) for item in label_parts if item)
        return float(match["latitude"]), float(match["longitude"]), label

    def lookup(
        self,
        location: str,
        latitude: Any = None,
        longitude: Any = None,
        enabled: bool = True,
    ) -> dict[str, Any]:
        if not enabled:
            return {
                "status": "skipped",
                "message": "Live weather lookup was not requested.",
                "source": None,
            }
        if not location.strip() and latitude in (None, "") and longitude in (None, ""):
            return {
                "status": "skipped",
                "message": "Add a location or use device coordinates to include live weather.",
                "source": None,
            }

        try:
            lat = self._coordinate(latitude, -90, 90)
            lon = self._coordinate(longitude, -180, 180)
            if (lat is None) != (lon is None):
                raise ValueError("Both latitude and longitude are required together.")
            if lat is None or lon is None:
                lat, lon, resolved_label = self._geocode(location.strip())
            else:
                resolved_label = location.strip() or f"{lat:.4f}, {lon:.4f}"

            data = self._get_json(
                FORECAST_URL,
                {
                    "latitude": lat,
                    "longitude": lon,
                    "current": (
                        "temperature_2m,relative_humidity_2m,precipitation,"
                        "weather_code,wind_speed_10m"
                    ),
                    "daily": (
                        "precipitation_probability_max,precipitation_sum,"
                        "temperature_2m_max,temperature_2m_min"
                    ),
                    "forecast_days": 3,
                    "timezone": "auto",
                },
            )
            current = data.get("current") or {}
            daily = data.get("daily") or {}
            return {
                "status": "live",
                "source": "Open-Meteo",
                "attribution_url": "https://open-meteo.com/",
                "location": {
                    "label": resolved_label,
                    "latitude": round(lat, 4),
                    "longitude": round(lon, 4),
                    "timezone": data.get("timezone"),
                },
                "current": {
                    "observed_at": current.get("time"),
                    "temperature_c": current.get("temperature_2m"),
                    "relative_humidity_pct": current.get("relative_humidity_2m"),
                    "precipitation_mm": current.get("precipitation"),
                    "wind_speed_kmh": current.get("wind_speed_10m"),
                    "weather_code": current.get("weather_code"),
                },
                "forecast": {
                    "dates": daily.get("time") or [],
                    "precipitation_probability_max_pct": daily.get(
                        "precipitation_probability_max"
                    )
                    or [],
                    "precipitation_sum_mm": daily.get("precipitation_sum") or [],
                    "temperature_max_c": daily.get("temperature_2m_max") or [],
                    "temperature_min_c": daily.get("temperature_2m_min") or [],
                },
            }
        except (ValueError, TypeError) as exc:
            return {"status": "unavailable", "source": None, "message": str(exc)}
        except (
            HTTPError,
            URLError,
            TimeoutError,
            json.JSONDecodeError,
            OSError,
        ) as exc:
            return {
                "status": "unavailable",
                "source": None,
                "message": f"Live weather could not be reached ({type(exc).__name__}).",
            }
