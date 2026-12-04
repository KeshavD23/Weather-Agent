
import os
import requests
from dotenv import load_dotenv

from constants import GROQ_API_TIMEOUT_SECONDS, GROQ_API_URL, GROQ_MODEL
from tools.weather_tool import WEATHER_TOOL

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


def call_groq(messages: list) -> str:
    if not GROQ_API_KEY:
        raise RuntimeError("GROQ_API_KEY is missing")

    response = requests.post(
        url=GROQ_API_URL,
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": GROQ_MODEL,
            "messages": messages,
            "tools": [WEATHER_TOOL],
            "tool_choice": "auto"
        },
        timeout=GROQ_API_TIMEOUT_SECONDS
    )

    response.raise_for_status()

    choices = response.json().get("choices", [])

    if not choices:
        raise ValueError("No response choices returned")

    return choices[0].get("message", {})


if __name__ == "__main__":
    try:
        result = call_groq(
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": "Hello!"}
            ]
        )
        print(result)

    except (requests.RequestException, RuntimeError, ValueError) as error:
        print(f"Groq API request failed: {error}")