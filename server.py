from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
import json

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


class WeatherHandler(BaseHTTPRequestHandler):
    def _send_json(self, status_code, payload):
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(payload, indent=2).encode("utf-8"))

    def do_GET(self):
        parsed = urlparse(self.path)
        query = parse_qs(parsed.query)
        city_query = query.get("q", ["London"])[0].strip().lower().replace(" ", "")

        if parsed.path in ("/", "/weather"):
            response = weather_data.get(
                city_query,
                {
                    "city": query.get("q", ["Unknown"])[0],
                    "temperatureC": 0,
                    "condition": "Unknown",
                    "forecast": ["No data"],
                },
            )
            self._send_json(200, {"ok": True, "data": response})
            return

        if parsed.path == "/health":
            self._send_json(200, {"status": "healthy"})
            return

        self._send_json(404, {"ok": False, "error": "Route not found"})


def run_server(port=3000):
    server_address = ("", port)
    httpd = HTTPServer(server_address, WeatherHandler)
    print(f"Weather server is running at http://localhost:{port}")
    print(f"Try: http://localhost:{port}/weather?q=London")
    httpd.serve_forever()


if __name__ == "__main__":
    run_server()
