import os
import requests

class WeatherForecastTool:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://api.openweathermap.org/data/2.5"

    def get_current_weather(self, location: str) -> dict:
        """
        Get the current weather for a given location.
        """
        try:
            url = f"{self.base_url}/weather"
            params = {
                "q": location,
                "appid": self.api_key,
                "units": "metric"
            }
            response = requests.get(url, params=params)
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Error fetching current weather: {response.status_code}")
                return {}
        except Exception as e:
            raise e

    def get_weather_forecast(self, location: str) -> dict:
        """
        Get the weather forecast for a given location.
        """
        try:
            url = f"{self.base_url}/forecast"
            params = {
                "q": location,
                "appid": self.api_key,
                "units": "metric"
            }

            response = requests.get(url, params=params)
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Error fetching weather forecast: {response.status_code}")
                return {}
        except Exception as e:
            raise e