GEOCODING_API_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_API_URL = "https://api.open-meteo.com/v1/forecast"
WEATHER_ARCHIVE_API_URL = "https://archive-api.open-meteo.com/v1/archive"
WEATHER_API_TIMEOUT_SECONDS = 10
WEATHER_API_MAX_PAST_DAYS = 92
WEATHER_API_MAX_FORECAST_DAYS = 16
WEATHER_ARCHIVE_EARLIEST_YEAR = 1940
DAILY_WEATHER_VARIABLES = (
	"temperature_2m_max",
	"temperature_2m_min",
	"apparent_temperature_max",
	"apparent_temperature_min",
	"weather_code",
	"wind_speed_10m_max",
	"precipitation_sum",
)
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
GROQ_API_TIMEOUT_SECONDS = 60
GROQ_AGENTIC_LOOP_MAX_RETRIES = 10