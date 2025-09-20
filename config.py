from dataclasses import dataclass
import os
from dotenv import load_dotenv

load_dotenv()

DEFAULT_BASE_URL = "https://api.openweathermap.org/data/2.5"

@dataclass(frozen=True)
class AppConfig:
    api_key: str
    base_url: str = DEFAULT_BASE_URL
    default_units: str = os.getenv("DEFAULT_UNITS", "metric")
    cache_expire_seconds: int = int(os.getenv("CACHE_EXPIRE_SECONDS", "900"))

def load_config() -> AppConfig:
    api_key = os.getenv("OWM_API_KEY")
    if not api_key:
        raise RuntimeError("Missing OWM_API_KEY. Create a .env file and set OWM_API_KEY=your_key.")
    return AppConfig(api_key=api_key)
