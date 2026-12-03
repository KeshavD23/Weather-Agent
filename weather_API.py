from datetime import date, timedelta

import requests

from constants import (
	DAILY_WEATHER_VARIABLES,
	GEOCODING_API_URL,
	WEATHER_API_MAX_FORECAST_DAYS,
	WEATHER_API_MAX_PAST_DAYS,
	WEATHER_API_TIMEOUT_SECONDS,
	WEATHER_ARCHIVE_API_URL,
	WEATHER_ARCHIVE_EARLIEST_YEAR,
	WEATHER_API_URL,
)


def get_weather(city: str, weather_date: date) -> dict:
	"""Look up a city's coordinates and fetch daily weather for the requested date."""
	if weather_date.year < WEATHER_ARCHIVE_EARLIEST_YEAR:
		raise ValueError(
			f"Weather data is available from {WEATHER_ARCHIVE_EARLIEST_YEAR} onward"
		)

	today = date.today()
	if weather_date > today + timedelta(days=WEATHER_API_MAX_FORECAST_DAYS):
		raise ValueError(
			f"Weather forecasts are available up to {WEATHER_API_MAX_FORECAST_DAYS} "
			"days ahead"
		)

	weather_url = WEATHER_API_URL
	if weather_date < today - timedelta(days=WEATHER_API_MAX_PAST_DAYS):
		weather_url = WEATHER_ARCHIVE_API_URL

	location_response = requests.get(
		GEOCODING_API_URL,
		params={"name": city, "count": 1, "language": "en", "format": "json"},
		timeout=WEATHER_API_TIMEOUT_SECONDS,
	)
	location_response.raise_for_status()
	locations = location_response.json().get("results", [])
	if not locations:
		raise ValueError(f"No location found for {city!r}")

	location = locations[0]
	weather_response = requests.get(
		weather_url,
		params={
			"latitude": location["latitude"],
			"longitude": location["longitude"],
			"daily": ",".join(DAILY_WEATHER_VARIABLES),
			"start_date": weather_date.isoformat(),
			"end_date": weather_date.isoformat(),
			"timezone": "auto",
		},
		timeout=WEATHER_API_TIMEOUT_SECONDS,
	)
	weather_response.raise_for_status()

	daily_weather = weather_response.json().get("daily", {})
	dates = daily_weather.get("time", [])
	requested_date = weather_date.isoformat()
	if requested_date not in dates:
		raise ValueError(f"No weather data available for {city!r} on {requested_date}")

	date_index = dates.index(requested_date)
	return {
		"city": location["name"],
		"country": location.get("country"),
		"date": requested_date,
		**{variable: daily_weather[variable][date_index] for variable in DAILY_WEATHER_VARIABLES},
	}


if __name__ == "__main__":
	try:
		print(get_weather("Jaipur", date.today()))
	except (requests.RequestException, ValueError) as error:
		print(f"Weather API request failed: {error}")
