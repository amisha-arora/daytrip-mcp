import json
from typing import Literal
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import urlopen

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Day Trip Weather")
City = Literal["Delhi", "Bangalore"]
POINTS = {"Delhi": (28.6139, 77.2090), "Bangalore": (12.9716, 77.5946)}


def weather_for(city: City) -> str:
    lat, lon = POINTS[city]
    query = urlencode({
        "latitude": lat, "longitude": lon, "timezone": "auto",
        "forecast_days": 3,
        "daily": "temperature_2m_max,precipitation_probability_max,wind_speed_10m_max",
    })
    url = f"https://api.open-meteo.com/v1/forecast?{query}"
    try:
        with urlopen(url, timeout=10) as response:
            daily = json.load(response)["daily"]
        lines = [f"{city} | Source: Open-Meteo | {url}"]
        for day, high, rain, wind in zip(
            daily["time"], daily["temperature_2m_max"],
            daily["precipitation_probability_max"], daily["wind_speed_10m_max"],
            strict=True,
        ):
            if None in (high, rain, wind):
                lines.append(f"{day}: incomplete forecast")
            else:
                lines.append(f"{day}: high {high}°C, peak precipitation chance "
                             f"{rain}%, maximum wind {wind} km/h")
        return "\n".join(lines)
    except HTTPError as error:
        return f"{city}: forecast unavailable (HTTP {error.code})."
    except (URLError, TimeoutError, ValueError, KeyError, TypeError):
        return f"{city}: forecast unavailable. Check the connection and retry."


@mcp.tool()
def forecast(city: City) -> str:
    """Get daily sightseeing weather for Delhi or Bangalore."""
    return weather_for(city)


@mcp.tool()
def compare_forecasts(first: City, second: City) -> str:
    """Fetch daily forecasts for two cities together for a day-trip comparison."""
    if first == second:
        raise ValueError("Choose two different cities to compare.")
    return f"{weather_for(first)}\n\n{weather_for(second)}"
@mcp.resource("trips://preferences")
def preferences() -> str:
    """Return the sightseeing preferences for this trip."""
    return "I like exploring on foot. Prefer dry weather and lighter wind."


@mcp.prompt()
def plan_day_trip(day: str) -> str:
    """Compare Delhi and Bangalore for outdoor sightseeing."""
    return (
        f"Help me choose where to go sightseeing on {day}. "
        "Use the supplied trip preferences and call compare_forecasts "
        "for Delhi and Bangalore. Compare the same local calendar date. "
        "Name the city you would choose and quote one weather detail "
        "from each city. Suggest a rain backup. If the requested date "
        "is outside the forecast or data is missing, say so."
    )

if __name__ == "__main__":
    mcp.run(transport="stdio")