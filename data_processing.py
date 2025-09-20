def process_weather_data(raw_data):
    """Extract key weather details from OpenWeatherMap API response"""
    if not raw_data:
        return None

    city = raw_data.get("city", {}).get("name", "Unknown City")
    list_data = raw_data.get("list", [])

    if not list_data:
        return None

    # Take the first forecast entry as "current-like"
    first = list_data[0]
    temp = first["main"].get("temp", 0)
    humidity = first["main"].get("humidity", 0)
    wind = first["wind"].get("speed", 0)
    condition = first["weather"][0].get("description", "Unknown").capitalize()

    return {
        "city": city,
        "temp": round(temp, 2),
        "humidity": humidity,
        "wind": round(wind, 2),
        "condition": condition,
        "forecast": list_data  # keep entire forecast for chart/analysis
    }
