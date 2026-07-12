import json
import sys
from urllib.parse import urlencode
from urllib.request import urlopen


def fetch_weather(city, port=3000):
    query = urlencode({"q": city})
    url = f"http://localhost:{port}/weather?{query}"

    with urlopen(url) as response:
        body = response.read().decode("utf-8")
        return json.loads(body)


if __name__ == "__main__":
    city = "London" if len(sys.argv) <= 1 else " ".join(sys.argv[1:])
    print(f"Fetching weather for: {city}")

    try:
        result = fetch_weather(city)
    except Exception as exc:
        print(f"Request failed: {exc}")
        sys.exit(1)

    if not result.get("ok"):
        print("Server returned an error:", result.get("error", "unknown"))
        sys.exit(1)

    weather = result["data"]
    print(f"\nCity: {weather['city']}")
    print(f"Temperature: {weather['temperatureC']}°C")
    print(f"Condition: {weather['condition']}")
    print("Forecast:")
    for idx, item in enumerate(weather["forecast"], start=1):
        print(f"  {idx}. {item}")
