import json
import sys
from urllib.parse import urlencode
from urllib.request import urlopen


def fetch_url(path, port=3000):
    url = f"http://localhost:{port}{path}"
    with urlopen(url) as response:
        body = response.read().decode("utf-8")
        return json.loads(body)


def print_weather(city, port=3000):
    payload = fetch_url(f"/weather?{urlencode({'q': city})}", port)
    if not payload.get("ok"):
        print("Server returned an error:", payload.get("error", "unknown"))
        return

    weather = payload["data"]
    print(f"\nCity: {weather['city']}")
    print(f"Temperature: {weather['temperatureC']}°C")
    print(f"Condition: {weather['condition']}")
    print("Forecast:")
    for idx, item in enumerate(weather["forecast"], start=1):
        print(f"  {idx}. {item}")


def print_cities(port=3000):
    payload = fetch_url("/cities", port)
    if payload.get("ok"):
        print("Available cities:")
        for name in payload.get("cities", []):
            print(f"- {name}")
    else:
        print("Failed to load cities:", payload.get("error", "unknown"))


def print_health(port=3000):
    payload = fetch_url("/health", port)
    if payload.get("status") == "healthy":
        print("Server health:")
        print(json.dumps(payload, indent=2))
    else:
        print("Failed to check health:", payload)


def print_usage():
    print("Usage:")
    print("  python client.py London")
    print("  python client.py New York")
    print("  python client.py cities")
    print("  python client.py health")


if __name__ == "__main__":
    port = 3000
    if len(sys.argv) <= 1:
        print_usage()
        sys.exit(0)

    command = sys.argv[1].strip().lower()
    if command == "cities":
        print_cities(port)
    elif command == "health":
        print_health(port)
    else:
        city = " ".join(sys.argv[1:])
        print(f"Fetching weather for: {city}")
        try:
            print_weather(city, port)
        except Exception as exc:
            print(f"Request failed: {exc}")
            sys.exit(1)
