import json
import threading
import time
import unittest
from http.server import HTTPServer
from urllib.request import urlopen

from server import WeatherHandler


class WeatherServerThread(threading.Thread):
    def __init__(self):
        super().__init__(daemon=True)
        self.server = HTTPServer(("localhost", 0), WeatherHandler)
        self.port = self.server.server_port

    def run(self):
        self.server.serve_forever()

    def stop(self):
        self.server.shutdown()
        self.server.server_close()


class WeatherServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.thread = WeatherServerThread()
        cls.thread.start()
        time.sleep(0.1)
        cls.base_url = f"http://localhost:{cls.thread.port}"

    @classmethod
    def tearDownClass(cls):
        cls.thread.stop()

    def fetch_json(self, path):
        with urlopen(self.base_url + path) as response:
            body = response.read().decode("utf-8")
            return json.loads(body)

    def test_weather_query(self):
        payload = self.fetch_json("/weather?q=London")
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["data"]["city"], "London")
        self.assertIn("temperatureC", payload["data"])

    def test_weather_path(self):
        payload = self.fetch_json("/weather/Tokyo")
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["data"]["city"], "Tokyo")

    def test_cities_endpoint(self):
        payload = self.fetch_json("/cities")
        self.assertTrue(payload["ok"])
        self.assertIn("London", payload["cities"])
        self.assertIn("Tokyo", payload["cities"])

    def test_health_endpoint(self):
        payload = self.fetch_json("/health")
        self.assertEqual(payload["status"], "healthy")
        self.assertIn("uptimeSeconds", payload)


if __name__ == "__main__":
    unittest.main()
