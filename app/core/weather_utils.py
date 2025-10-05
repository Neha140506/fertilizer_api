import requests

def get_location():
    try:
        response = requests.get("http://ip-api.com/json/").json()
        if response.get("status") == "success":
            return response.get("lat"), response.get("lon"), response.get("city"), response.get("regionName")
        else:
            return None, None, "Unknown", "Unknown"
    except requests.RequestException:
        return None, None, "Unknown", "Unknown"

def get_weather_forecast(location, api_key):
    url = "https://api.tomorrow.io/v4/weather/forecast"
    params = {"location": location, "apikey": api_key, "units": "metric", "timesteps": "1d"}
    response = requests.get(url, params=params)
    response.raise_for_status()
    weather_data = response.json()

    daily_forecasts = weather_data['timelines']['daily'][:5]
    total_temp = sum(day['values']['temperatureAvg'] for day in daily_forecasts)
    total_humidity = sum(day['values']['humidityAvg'] for day in daily_forecasts)
    rain_days = sum(1 for day in daily_forecasts if day['values'].get('precipitationProbabilityAvg', 0) > 40)
    
    num_days = len(daily_forecasts)
    avg_temp = total_temp / num_days
    avg_humidity = total_humidity / num_days
    summary = f"Avg. Temp: {avg_temp:.1f}°C, Avg. Humidity: {avg_humidity:.1f}%. {rain_days} day(s) with a notable chance of rain."
    return avg_temp, avg_humidity, summary, rain_days
