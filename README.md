# weather-or-wether-mcp

## Aim

This project exposes current weather information as a [Model Context Protocol
(MCP)](https://modelcontextprotocol.io/) tool. MCP-compatible clients can request
the current temperature for a location by providing its latitude and longitude.
Weather data is retrieved from the [Open-Meteo API](https://open-meteo.com/).

## What it does

- Provides the `get_current_weather` MCP tool with latitude and longitude inputs.
- Validates coordinates against their geographic ranges.
- Returns the current temperature, unit, observation time, and data source.
- Uses a five-second request timeout and reports timeout errors to the MCP client.
- Communicates over MCP's standard input/output (`stdio`) transport.

## Tools and technologies

- **Python 3.12+** for the implementation.
- **MCP Python SDK** to define and run the MCP server and tool.
- **httpx** to make requests to Open-Meteo.
- **Pydantic** field constraints for validating tool arguments.
- **uv** and **uv_build** for Python environment and package management/building.
- **pytest** and **Ruff** are included as development dependencies for tests and linting.

## Run locally

Install dependencies with [uv](https://docs.astral.sh/uv/):

```bash
uv sync
```

Start the MCP server over stdio:

```bash
uv run python -m weather_or_wether_mcp.server
```

Configure your MCP client to launch that command from the project directory.
The server calls Open-Meteo when the client invokes `get_current_weather`.

## Progress check

**Status:** Initial implementation is in place.

- [x] MCP tool fetches current temperature from Open-Meteo for supplied coordinates.
- [x] Latitude and longitude ranges are validated.
- [x] Weather requests have a timeout and report timeout errors to the MCP client.
<<<<<<< HEAD
- [ ] Add automated tests.
- [ ] Verify and complete the installed command-line entry point.
