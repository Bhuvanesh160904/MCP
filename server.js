const http = require('http');
const url = require('url');

const weatherData = {
  london: {
    city: 'London',
    temperatureC: 15,
    condition: 'Cloudy',
    forecast: ['Cloudy', 'Light rain', 'Partly sunny']
  },
  tokyo: {
    city: 'Tokyo',
    temperatureC: 23,
    condition: 'Sunny',
    forecast: ['Sunny', 'Sunny', 'Light showers']
  },
  newyork: {
    city: 'New York',
    temperatureC: 20,
    condition: 'Partly cloudy',
    forecast: ['Partly cloudy', 'Rain', 'Clear']
  }
};

const server = http.createServer((req, res) => {
  const parsed = url.parse(req.url, true);
  const { pathname, query } = parsed;

  if (pathname === '/' || pathname === '/weather') {
    const cityKey = (query.q || 'london').toString().trim().toLowerCase().replace(/\s+/g, '');
    const response = weatherData[cityKey] || {
      city: query.q || 'Unknown',
      temperatureC: 0,
      condition: 'Unknown',
      forecast: ['No data']
    };

    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ ok: true, data: response }, null, 2));
    return;
  }

  if (pathname === '/health') {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ status: 'healthy', uptimeSeconds: process.uptime().toFixed(0) }));
    return;
  }

  res.writeHead(404, { 'Content-Type': 'application/json' });
  res.end(JSON.stringify({ ok: false, error: 'Route not found' }));
});

const port = process.env.PORT || 3000;
server.listen(port, () => {
  console.log(`Weather server is running at http://localhost:${port}`);
  console.log('Try: http://localhost:%d/weather?q=London', port);
});
