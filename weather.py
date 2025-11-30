import requests


def give_periods():
    lat = 40.3504
    lon = -74.6571


    headers = {
        "User-Agent": "MyWeatherApp (vedhesh.kamaraj@hotmail.com)"
    }

    area_weather_url = f"https://api.weather.gov/points/{lat},{lon}"
    area_response = requests.get(area_weather_url, headers=headers).json()

    area_forecast_url = area_response["properties"]["forecast"]

    forecast =  requests.get(area_forecast_url, headers=headers).json()
    periods = forecast["properties"]["periods"]

    return periods



def get_morning_weather(periods):
    for p in periods:
        name = p["name"]

        if "Night" in name:
            continue

        if "This" in name:
            continue

        if "Tonight" in name:
            continue

        return p["detailedForecast"]   
    
    return None
       





