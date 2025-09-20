from flask import Flask, render_template, request
from api_client import APIClient
from data_fetcher import WeatherService   # ✅ correct
from data_processing import process_weather_data
from analysis import analyze_forecast
from visualization import plot_forecast
import os

app = Flask(__name__)

# OpenWeatherMap details
API_KEY = "9684e35b69ca3957d417d32848a05a9f"
BASE_URL = "https://api.openweathermap.org/data/2.5"

# Create API client & service once
client = APIClient(BASE_URL, API_KEY)
service = WeatherService(client)

@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    chart_path = None
    analysis = None

    if request.method == "POST":
        city = request.form.get("city")
        units = request.form.get("units", "metric")

        # Fetch forecast data
        raw_data = service.forecast_by_city(city=city, units=units)

        if raw_data:
            weather = process_weather_data(raw_data)
            analysis = analyze_forecast(weather)

            # Save chart in static folder
            chart_path = plot_forecast(weather, save_path="static/forecast.png")

    return render_template("index.html", weather=weather, chart_path=chart_path, analysis=analysis)


if __name__ == "__main__":
    app.run(debug=True)
