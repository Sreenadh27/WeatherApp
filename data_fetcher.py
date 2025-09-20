from typing import Dict, Any
from api_client import APIClient

class WeatherService:
    """Wraps OpenWeatherMap endpoints.
    - Current weather: /data/2.5/weather
    - 5 day / 3 hour forecast: /data/2.5/forecast
    """
    def __init__(self, client: APIClient) -> None:
        self.client = client

    # Current Weather
    def current_by_city(self, city: str, units: str = "metric", lang: str = "en") -> Dict[str, Any]:
        return self.client.get("weather", {"q": city, "units": units, "lang": lang})

    def current_by_zip(self, zip_code: str, units: str = "metric", lang: str = "en") -> Dict[str, Any]:
        return self.client.get("weather", {"zip": zip_code, "units": units, "lang": lang})

    def current_by_coords(self, lat: float, lon: float, units: str = "metric", lang: str = "en") -> Dict[str, Any]:
        return self.client.get("weather", {"lat": lat, "lon": lon, "units": units, "lang": lang})

    # Forecast (5d/3h)
    def forecast_by_city(self, city: str, units: str = "metric", lang: str = "en") -> Dict[str, Any]:
        return self.client.get("forecast", {"q": city, "units": units, "lang": lang})

    def forecast_by_zip(self, zip_code: str, units: str = "metric", lang: str = "en") -> Dict[str, Any]:
        return self.client.get("forecast", {"zip": zip_code, "units": units, "lang": lang})

    def forecast_by_coords(self, lat: float, lon: float, units: str = "metric", lang: str = "en") -> Dict[str, Any]:
        return self.client.get("forecast", {"lat": lat, "lon": lon, "units": units, "lang": lang})
