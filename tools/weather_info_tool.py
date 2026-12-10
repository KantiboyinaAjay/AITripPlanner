import os
from typing import Any, Literal, Optional, Dict, List
from dotenv import load_dotenv
from langchain_core.tools import tool
from utils.weather_info import WeatherForecastTool

class WeatherInfoTool:
    def __init__(self):
        load_dotenv()
        self.api_key = os.getenv("OPENWEATHERMAP_API_KEY")
        self.weather_service = WeatherForecastTool(self.api_key)
        self.weather_tool_list = self._setup_tools()

    def _setup_tools(self) -> List:

        @tool
        def get_current_weather(location: str) -> str:
            """Get current weather information for a specified location."""
            weather_data = self.weather_service.get_current_weather(location)
            # print(weather_data)
            if weather_data:
                temp = weather_data.get("main", {}).get("temp", "N/A")
                desc = weather_data.get("weather", [{}])[0].get("description", "N/A")
                return f"The current temperature in {location} is {temp}°C, {desc}."
            return f"Could not retrieve weather data for {location}."

        @tool
        def get_weather_forecast(location: str) -> str:
            """Get weather forecast information for a specified location."""
            forecast_data = self.weather_service.get_weather_forecast(location)
            # print(forecast_data)
            if forecast_data and "list" in forecast_data:
                forecast_summary = []
                for i in range(len(forecast_data["list"])):
                    item = forecast_data["list"][i]
                    date = item['dt_txt'].split(' ')[0]
                    temp = item['main']['temp']
                    desc = item['weather'][0]['description']
                    forecast_summary.append(f"{date}: {temp}°C, {desc}")
                return f"weather forecast for {location}:\n" + "\n".join(forecast_summary)
            return f"Could not retrieve weather forecast for {location}."
        return [get_current_weather, get_weather_forecast]