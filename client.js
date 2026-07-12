const http = require('http');
const { URL } = require('url');

const city = process.argv[2] || 'London';
const port = process.env.PORT || 3000;
const endpoint = new URL(`http://localhost:${port}/weather`);
endpoint.searchParams.set('q', city);

function fetchWeather(url) {
  return new Promise((resolve, reject) => {
    http.get(url, (res) => {
      let body = '';
      res.on('data', (chunk) => (body += chunk));
      res.on('end', () => {
        try {
          const parsed = JSON.parse(body);
          resolve(parsed);
        } catch (error) {
          reject(new Error(`Failed to parse JSON: ${error.message}`));
        }
      });
    }).on('error', reject);
  });
}

(async () => {
  console.log(`Fetching weather for: ${city}`);
  try {
    const result = await fetchWeather(endpoint.href);
    if (!result.ok) {
      console.error('Server returned an error:', result.error || 'unknown');
      process.exit(1);
    }

    const weather = result.data;
    console.log(`\nCity: ${weather.city}`);
    console.log(`Temperature: ${weather.temperatureC}°C`);
    console.log(`Condition: ${weather.condition}`);
    console.log('Forecast:');
    weather.forecast.forEach((line, idx) => {
      console.log(`  ${idx + 1}. ${line}`);
    });
  } catch (error) {
    console.error('Request failed:', error.message);
    process.exit(1);
  }
})();
