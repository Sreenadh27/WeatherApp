from datetime import datetime, timezone
import math
from typing import Optional
import pytz

def c_to_f(c: float) -> float:
    return c * 9/5 + 32

def f_to_c(f: float) -> float:
    return (f - 32) * 5/9

def ms_to_kmh(ms: float) -> float:
    return ms * 3.6

def kmh_to_ms(kmh: float) -> float:
    return kmh / 3.6

def unix_to_local(ts: int, tz_name: Optional[str] = None) -> datetime:
    dt = datetime.fromtimestamp(ts, tz=timezone.utc)
    if tz_name:
        tz = pytz.timezone(tz_name)
    else:
        tz = datetime.now().astimezone().tzinfo
    return dt.astimezone(tz)

def round_half_up(n: float, ndigits: int = 0) -> float:
    multiplier = 10 ** ndigits
    return math.floor(n*multiplier + 0.5) / multiplier
