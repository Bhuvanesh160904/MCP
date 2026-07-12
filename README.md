# Weather Server and Client Example

A minimal Node.js example that creates a simple HTTP weather server and a client that requests weather data.

## Files

- `server.js` - HTTP server with a `/weather` route
- `client.js` - CLI client that requests weather data from the server
- `package.json` - project metadata and start scripts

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

2. Run the Python client:

```powershell
python client.py London
```

3. Try other cities:

```powershell
python client.py Tokyo
python client.py "New York"
```

## Notes

- The server listens on port `3000` by default.
- If the city is not recognized, the server returns a default placeholder response.
- You can also query the server directly in a browser:

```text
http://localhost:3000/weather?q=London
```
