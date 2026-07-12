# Weather Server and Client Example

A minimal Node.js + Python example that creates a simple HTTP weather server and clients that request weather data.

## Files

- `server.js` - Node.js HTTP server with a `/weather` route
- `client.js` - Node.js client that requests weather data from the server
- `server.py` - Python HTTP server with extra endpoints
- `client.py` - Python client for weather, `cities`, and `health`
- `requirements.txt` - Python dependency note
- `package.json` - project metadata and start scripts
- `.gitignore` - files to ignore in Git
- `LICENSE` - project license
- `CONTRIBUTING.md` - contribution guidelines
- `test_weather.py` - Python tests for the weather server

## Run the example

1. Open a terminal in `c:\Users\BHUVANESH\OneDrive\Desktop\git-study`
2. Start the server:

```powershell
node server.js
```

3. In another terminal, run the client:

```powershell
node client.js London
```

4. Try other cities:

```powershell
node client.js Tokyo
node client.js "New York"
```

## Python example

1. Start the Python server:

```powershell
python server.py
```

2. In another terminal, run the Python client:

```powershell
python client.py London
```

3. Try other commands:

```powershell
python client.py Tokyo
python client.py "New York"
python client.py cities
python client.py health
```

## Notes

- The server listens on port `3000` by default.
- If the city is not recognized, the server returns a default placeholder response.
- You can also query the server directly in a browser:

```text
http://localhost:3000/weather?q=London
```

## Tests

Run the Python tests locally:

```powershell
python test_weather.py
```
