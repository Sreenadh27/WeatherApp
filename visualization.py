import matplotlib
matplotlib.use("Agg")  # Use non-GUI backend so Flask can save images
import matplotlib.pyplot as plt

def plot_forecast(weather, save_path="static/forecast.png"):
    """
    Plots forecast temperatures from processed weather data.
    Expects weather to be a dict with 'dates' and 'temps'.
    Saves the plot to save_path and returns the path.
    """
    if not weather or "dates" not in weather or "temps" not in weather:
        return None

    dates = weather["dates"]
    temps = weather["temps"]

    plt.figure(figsize=(10, 5))
    plt.plot(dates, temps, marker="o", linestyle="-", color="blue", label="Temperature (°C)")
    plt.title("5-Day Weather Forecast")
    plt.xlabel("Date & Time")
    plt.ylabel("Temperature (°C)")
    plt.xticks(rotation=45, ha="right")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    plt.savefig(save_path)
    plt.close()

    return save_path
