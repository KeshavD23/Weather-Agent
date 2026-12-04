# Weather-Agent

`get_weather(city, weather_date)` in `weather_API.py` returns daily weather for
a `datetime.date`. The example entry point requests Jaipur's weather for today.
Forecasts cover the previous 92 days through 16 days ahead; older dates use
Open-Meteo's historical archive, which starts in 1940.

`LLM_API.py` sends the weather data to Groq for a concise summary. Add your
Groq key to `.env`; model and timeout settings can also be configured there.
The `.env` file is ignored by Git. Install dependencies with
`pip install -r requirements.txt`.