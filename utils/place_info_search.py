
import os
import json
import requests
from langchain_tavily import TavilySearch

class GeoapifyPlaceSearchTool:
    def __init__(self, api_key: str):
        self.api_key = api_key
    
    def geoapify_search_attractions(self, place: str) -> dict:
        """
        Searches for attractions in the specified place using Geoapify API.
        """
        return self.geoapify_search(place, "tourism.attraction,entertainment.museum,entertainment.culture")
    
    def geoapify_search_restaurants(self, place: str) -> dict:
        """
        Searches for available restaurants in the specified place using Geoapify API.
        """
        return self.geoapify_search(place, "catering.restaurant,catering.cafe")
    
    def geoapify_search_activity(self, place: str) -> dict:
        """
        Searches for popular activities in the specified place using Geoapify API.
        """
        return self.geoapify_search(place, "leisure,activity,entertainment")

    def geoapify_search_transportation(self, place: str) -> dict:
        """
        Searches for available modes of transportation in the specified place using Geoapify API.
        """
        return self.geoapify_search(place, "public_transport,airport,railway")

    def geoapify_search(self, place: str, categories: str) -> dict:
        geocode_url = "https://api.geoapify.com/v1/geocode/search"
        places_url = "https://api.geoapify.com/v2/places"

        geocode_params = {
            "text": place,
            "format": "json",
            "limit": 1,
            "apiKey": self.api_key
        }

        geocode_response = requests.get(geocode_url, params=geocode_params)
        geocode_response.raise_for_status()
        geocode_data = geocode_response.json()

        if not geocode_data.get("results"):
            raise ValueError(f"Location not found: {place}")

        lat = geocode_data["results"][0]["lat"]
        lon = geocode_data["results"][0]["lon"]

        places_params = {
            "categories": categories,
            "filter": f"circle:{lon},{lat},10000",
            "bias": f"proximity:{lon},{lat}",
            "limit": 20,
            "apiKey": self.api_key
        }

        places_response = requests.get(places_url, params=places_params)
        places_response.raise_for_status()
        places_data = places_response.json()

        results = []

        for feature in places_data.get("features", []):
            properties = feature.get("properties", {})

            results.append({
                "name": properties.get("name", "Unknown"),
                "address": properties.get("formatted", "Address unavailable"),
                "category": properties.get("categories", []),
                "latitude": properties.get("lat"),
                "longitude": properties.get("lon")
            })

        return results


class TavilyPlaceSearchTool:
    def __init__(self):
        pass

    def tavily_search_attractions(self, place: str) -> dict:
        """
        Searches for attractions in the specified place using TavilySearch.
        """
        tavily_tool = TavilySearch(topic="general", include_answer="advanced")
        result = tavily_tool.invoke({"query": f"top attractive places in and around {place}"})
        if isinstance(result, dict) and result.get("answer"):
            return result["answer"]
        return result
    
    def tavily_search_restaurants(self, place: str) -> dict:
        """
        Searches for available restaurants in the specified place using TavilySearch.
        """
        tavily_tool = TavilySearch(topic="general", include_answer="advanced")
        result = tavily_tool.invoke({"query": f"what are the top 10 restaurants and eateries in and around {place}."})
        if isinstance(result, dict) and result.get("answer"):
            return result["answer"]
        return result
    
    def tavily_search_activity(self, place: str) -> dict:
        """
        Searches for popular activities in the specified place using TavilySearch.
        """
        tavily_tool = TavilySearch(topic="general", include_answer="advanced")
        result = tavily_tool.invoke({"query": f"activities in and around {place}"})
        if isinstance(result, dict) and result.get("answer"):
            return result["answer"]
        return result

    def tavily_search_transportation(self, place: str) -> dict:
        """
        Searches for available modes of transportation in the specified place using TavilySearch.
        """
        tavily_tool = TavilySearch(topic="general", include_answer="advanced")
        result = tavily_tool.invoke({"query": f"What are the different modes of transportations available in {place}"})
        if isinstance(result, dict) and result.get("answer"):
            return result["answer"]
        return result
