"""
weather_tool.py
Fetches live weather information for any city using the Open-Meteo API.
The Open-Meteo API URLs are loaded from the .env file.
"""

import os        # Used to read API URLs from environment variables (.env)
import requests  # Used to make HTTP GET requests to Open-Meteo


# Simple lookup table to turn Open-Meteo numeric weather codes into readable text
WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Foggy",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    80: "Rain showers",
    81: "Moderate rain showers",
    82: "Heavy rain showers",
    95: "Thunderstorm",
}


def get_weather(city):
    """
    Look up live weather for a city using the Open-Meteo Geocoding + Forecast APIs.
    Reuses the two-step Open-Meteo pattern from our earlier Python assignment.
    """
    # Make sure a non-empty city name was given
    if not city or not str(city).strip():
        return {"error": "Please provide a valid city name."}

    city_query = str(city).strip()

    # Step 1: Read the Open-Meteo API URLs from the .env file
    geo_url = os.getenv("OPEN_METEO_GEO_URL")
    weather_url = os.getenv("OPEN_METEO_WEATHER_URL")

    if not geo_url or not weather_url:
        return {
            "error": (
                "Open-Meteo URLs are missing. Add OPEN_METEO_GEO_URL and "
                "OPEN_METEO_WEATHER_URL to your .env file."
            )
        }

    try:
        # Step 2: Convert the city name into latitude and longitude
        geo_params = {
            "name": city_query,
            "count": 1,
            "language": "en",
            "format": "json",
        }
        geo_response = requests.get(geo_url, params=geo_params, timeout=10)
        geo_response.raise_for_status()
        geo_data = geo_response.json()

        # Stop with a friendly message if the city does not exist
        if "results" not in geo_data or not geo_data["results"]:
            return {"error": f"City '{city_query}' was not found."}

        location = geo_data["results"][0]
        latitude = location["latitude"]
        longitude = location["longitude"]
        city_name = location["name"]
        country = location.get("country", "")

        # Step 3: Fetch current weather and today's min/max temperatures from Open-Meteo
        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "current": "temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code",
            "daily": "temperature_2m_max,temperature_2m_min",
            "forecast_days": 1,
            "timezone": "auto",
        }
        weather_response = requests.get(weather_url, params=weather_params, timeout=10)
        weather_response.raise_for_status()
        weather_data = weather_response.json()

        # Step 4: Pull out the fields we want to return to the LLM
        current = weather_data["current"]
        daily = weather_data["daily"]
        code = current.get("weather_code")
        condition = WEATHER_CODES.get(code, f"Weather code {code}")

        return {
            "city": city_name,
            "country": country,
            "condition": condition,
            "temperature_c": current.get("temperature_2m"),
            "humidity_percent": current.get("relative_humidity_2m"),
            "wind_speed_kmh": current.get("wind_speed_10m"),
            "today_min_c": daily["temperature_2m_min"][0],
            "today_max_c": daily["temperature_2m_max"][0],
        }

    except requests.exceptions.Timeout:
        return {"error": "The weather service timed out. Please try again."}
    except requests.exceptions.RequestException as err:
        return {"error": f"Could not reach the Open-Meteo weather API: {err}"}
    except (KeyError, IndexError, TypeError, ValueError) as err:
        return {"error": f"Could not read the weather data properly: {err}"}


# Tool schema tells the LLM when and how to call get_weather()
WEATHER_TOOL_SCHEMA = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": (
            "Get current weather conditions (temperature, humidity, wind speed, and "
            "today's min/max temperature) for a given city using Open-Meteo."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "The city name, for example 'Kochi', 'London', or 'Tokyo'.",
                },
            },
            "required": ["city"],
        },
    },
}
