from typing import Any, Dict, Optional
import logging
import time

import requests
from requests import Session
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

try:
    import requests_cache
except Exception:
    requests_cache = None

logger = logging.getLogger(__name__)

class APIClient:
    def __init__(
        self,
        base_url: str,
        api_key: str,
        cache_expire_seconds: int = 900,
        use_cache: bool = True,
        timeout: int = 15,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.timeout = timeout

        if use_cache and requests_cache is not None:
            self.session: Session = requests_cache.CachedSession(
                "weather_cache",
                backend="sqlite",
                expire_after=cache_expire_seconds,
            )
        else:
            self.session = requests.Session()

        retries = Retry(
            total=3,
            backoff_factor=0.5,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["GET"],
            raise_on_status=False,
        )
        adapter = HTTPAdapter(max_retries=retries)
        self.session.mount("https://", adapter)
        self.session.mount("http://", adapter)

    def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        params = params or {}
        params["appid"] = self.api_key
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        logger.debug("GET %s params=%s", url, params)
        resp = self.session.get(url, params=params, timeout=self.timeout)

        if resp.status_code == 429:
            retry_after = int(resp.headers.get("Retry-After", "1"))
            logger.warning("Rate limited. Sleeping for %s seconds...", retry_after)
            time.sleep(retry_after)
            resp = self.session.get(url, params=params, timeout=self.timeout)

        resp.raise_for_status()
        return resp.json()
