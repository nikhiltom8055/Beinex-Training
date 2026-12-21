
import requests
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Get city name from the user
city = input("Enter city name: ")

# Step 2: Find the city coordinates
geo_url = "https://geocoding-api.open-meteo.com/v1/search"

geo_params = {
    "name": city,
    "count": 1,
    "language": "en",
    "format": "json"
}

try:
    geo_response = requests.get(geo_url, params=geo_params, timeout=10)
    geo_response.raise_for_status()

    geo_data = geo_response.json()

    if "results" not in geo_data or not geo_data["results"]:
        print("City not found. Please try another city.")
    else:
        location = geo_data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]

        city_name = location["name"]
        country = location.get("country", "")

        print(f"\nWeather data for {city_name}, {country}")

        # Step 3: Get weather data
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_params = {
            "latitude": latitude,
            "longitude": longitude,
            "daily": "temperature_2m_max,temperature_2m_min,temperature_2m_mean",
            "forecast_days": 7,
            "timezone": "auto"
        }

        weather_response = requests.get(
            weather_url,
            params=weather_params,
            timeout=10
        )
        weather_response.raise_for_status()

        weather_data = weather_response.json()

        # Step 4: Convert data into a Pandas DataFrame
        daily = weather_data["daily"]

        df = pd.DataFrame({
            "Date": daily["time"],
            "Minimum Temperature": daily["temperature_2m_min"],
            "Maximum Temperature": daily["temperature_2m_max"],
            "Average Temperature": daily["temperature_2m_mean"]
        })

        print("\nWeather Data:")
        print(df)

        # Step 5: Calculate temperature statistics
        min_temp = df["Minimum Temperature"].min()
        max_temp = df["Maximum Temperature"].max()
        avg_temp = df["Average Temperature"].mean()

        print("\nTemperature Summary")
        print("-------------------")
        print("Minimum Temperature:", round(min_temp, 2), "°C")
        print("Maximum Temperature:", round(max_temp, 2), "°C")
        print("Average Temperature:", round(avg_temp, 2), "°C")

        # Step 6: Create a temperature trend chart
        plt.figure(figsize=(10, 5))

        plt.plot(
            df["Date"],
            df["Average Temperature"],
            marker="o",
            label="Average Temperature"
        )

        plt.title(f"7-Day Temperature Trend - {city_name}")
        plt.xlabel("Date")
        plt.ylabel("Temperature (°C)")
        plt.xticks(rotation=45)
        plt.grid(True)
        plt.legend()
        plt.tight_layout()

        plt.savefig("temperature_trend.png")
        plt.show()

        # Step 7: Export data to CSV
        df.to_csv("weather_data.csv", index=False)

        print("\nWeather data exported to weather_data.csv")
        print("Temperature chart saved as temperature_trend.png")

except requests.exceptions.RequestException as error:
    print("API connection error:", error)

except (KeyError, TypeError) as error:
    print("Could not process the weather data:", error)
