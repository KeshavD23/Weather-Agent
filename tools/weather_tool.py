import json
from datetime import date

from services.weather_service import get_weather

WEATHER_TOOL = {
    "type": "function",
    "function": {
        "name": "get_weather",
        "description": "Get weather information for a city on a specific date.",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "Name of the city"
                },
                "weather_date": {
                    "type": "string",
                    "description": "Date in YYYY-MM-DD format"
                }
            },
            "required": ["city", "weather_date"],
            "additionalProperties": False
        }
    }
}

def execute_weather_tool(arguments: dict) -> str:

    city = arguments.get("city")
    weather_date = arguments.get("weather_date")

    if not isinstance(city, str) or not city.strip():
        raise ValueError("A valid city is required")

    if not isinstance(weather_date, str):
        raise ValueError("A valid date is required")

    parsed_date = date.fromisoformat(weather_date)

    weather_data = get_weather(
        city=city.strip(),
        weather_date=parsed_date
    )

    return json.dumps(weather_data)


if __name__ == "__main__":
    try:
        result = execute_weather_tool({
            "city": "New York",
            "weather_date": "2023-09-15"
        })
        print(result)
    except ValueError as error:
        print(f"Error: {error}")