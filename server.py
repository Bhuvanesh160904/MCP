from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import json
import time

weather_data = {
    "london": {
        "city": "London",
        "temperatureC": 15,
        "condition": "Cloudy",
        "forecast": ["Cloudy", "Light rain", "Partly sunny"],
    },
    "tokyo": {
        "city": "Tokyo",
        "temperatureC": 23,
        "condition": "Sunny",
        "forecast": ["Sunny", "Sunny", "Light showers"],
    },
    "newyork": {
        "city": "New York",
        "temperatureC": 20,
        "condition": "Partly cloudy",
        "forecast": ["Partly cloudy", "Rain", "Clear"],
    },
}

start_time = time.time()
request_count = 0


def normalize_city(value):
    return value.strip().lower().replace(" ", "")


def available_cities():
    return [data["city"] for data in weather_data.values()]


def get_weather_for(city_name):
    key = normalize_city(city_name)
    return weather_data.get(
        key,
        {
            "city": city_name,
            "temperatureC": 0,
            "condition": "Unknown",
            "forecast": ["No data"],
        },
    )


class WeatherHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code, payload):
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(payload, indent=2).encode("utf-8"))

    def _increment_request_count(self):
        global request_count
        request_count += 1

    def do_GET(self):
        self._increment_request_count()
        parsed = urlparse(self.path)
        query = parse_qs(parsed.query)
        path_parts = [part for part in parsed.path.split("/") if part]

        if parsed.path in ("/", "/weather") or (len(path_parts) == 2 and path_parts[0] == "weather"):
            if len(path_parts) == 2:
                city_name = path_parts[1]
            else:
                city_name = query.get("q", ["London"])[0]
            response = get_weather_for(city_name)
            self._send_json(200, {"ok": True, "data": response})
            return

        if parsed.path == "/cities":
            self._send_json(200, {"ok": True, "cities": available_cities()})
            return

        if parsed.path == "/health":
            uptime = int(time.time() - start_time)
            self._send_json(200, {"status": "healthy", "uptimeSeconds": uptime, "requests": request_count})
            return

        self._send_json(404, {"ok": False, "error": "Route not found"})

    def log_message(self, format, *args):
        return


def run_server(port=3000):
    server_address = ("", port)
    httpd = HTTPServer(server_address, WeatherHandler)
    print(f"Weather server is running at http://localhost:{port}")
    print(f"Try: http://localhost:{port}/weather?q=London")
    print(f"Or: http://localhost:{port}/weather/New York")
    print(f"List cities: http://localhost:{port}/cities")
    httpd.serve_forever()


if __name__ == "__main__":
    run_server()
