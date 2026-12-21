# Weather Data Analyzer

## Project Overview

The Weather Data Analyzer is a Python project that retrieves weather
forecast data for a city using the Open-Meteo API. It processes the data
using Pandas, calculates temperature statistics, generates a temperature
trend chart, and exports the results to a CSV file.

## Project Structure

``` text
21-12-2026/
│
├── Afternoon/
│   ├── temperature_trend.png
│   ├── weather_data.csv
│   └── weather.py
│
├── Forenoon/
│
├── .gitignore
└── new.py
```

## Technologies Used

-   Python
-   Requests
-   Pandas
-   Matplotlib
-   Open-Meteo API

## Features

1.  Accepts a city name from the user.
2.  Retrieves the city's latitude and longitude using the Open-Meteo
    Geocoding API.
3.  Fetches a 7-day weather forecast.
4.  Converts the weather response into a Pandas DataFrame.
5.  Calculates minimum, maximum, and average temperatures.
6.  Generates a temperature trend chart.
7.  Exports the processed weather data into a CSV file.

## Installation

Install the required Python libraries:

``` bash
pip install requests pandas matplotlib
```

## How to Run

Open a terminal in the `Afternoon` folder and run:

``` bash
python weather.py
```

Enter a city name when prompted. For example:

``` text
Enter city name: Kochi
```

## Output Files

After successful execution, the following files are available inside the
`Afternoon` folder:

  File                      Description
  ------------------------- ----------------------------
  `weather.py`              Main Python implementation
  `weather_data.csv`        Processed weather data
  `temperature_trend.png`   Temperature trend chart

## API Used

**Open-Meteo API**

-   Geocoding API: https://geocoding-api.open-meteo.com/
-   Weather Forecast API: https://api.open-meteo.com/

No API key is required for these endpoints.

## Conclusion

This project demonstrates Python API integration, JSON data handling,
Pandas DataFrame operations, statistical calculations, data
visualization, and CSV file export.

**Note:** The project retrieves weather forecast data, not historical
weather observations.
