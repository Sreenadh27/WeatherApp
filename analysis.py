def analyze_forecast(weather):
    """Analyze forecast data for insights"""
    if not weather or "forecast" not in weather:
        return None

    forecast = weather["forecast"]

    temps = [entry["main"]["temp"] for entry in forecast]
    humidities = [entry["main"]["humidity"] for entry in forecast]
    conditions = [entry["weather"][0]["description"] for entry in forecast]

    avg_temp = round(sum(temps) / len(temps), 2)
    avg_humidity = round(sum(humidities) / len(humidities), 2)

    # find most common weather condition
    from collections import Counter
    most_common_condition = Counter(conditions).most_common(1)[0][0]

    summary = (
        f"Average Temp: {avg_temp}°C, "
        f"Avg Humidity: {avg_humidity}%, "
        f"Typical Weather: {most_common_condition}"
    )

    return {
        "avg_temp": avg_temp,
        "avg_humidity": avg_humidity,
        "most_common_condition": most_common_condition,
        "summary": summary,
    }
