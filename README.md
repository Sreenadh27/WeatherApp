# Weather Forecast Management System (Python)

Modular project using OpenWeatherMap API.

## Setup
1) Create virtualenv and install requirements:
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```
2) Copy `.env.example` to `.env` and set your key:
```ini
OWM_API_KEY=YOUR_KEY
DEFAULT_UNITS=metric
CACHE_EXPIRE_SECONDS=900
```
3) Run examples:
```bash
python app.py --city "Hyderabad" --units metric --plot hourly daily
python app.py --zip 94040,US
python app.py --lat 17.3850 --lon 78.4867
```
