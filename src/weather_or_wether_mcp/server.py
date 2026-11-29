from typing import Annotated

import httpx
from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import Field

from weather_or_wether_mcp.weather import call_weather_api

mcp_server = MCPServer('WeatherMeteo')

@mcp_server.tool()
def get_current_weather(latitude: Annotated[float, Field(ge=-90, le=90)], longitude: Annotated[float,Field(ge=-180, le=180)]) -> dict[str, float | str]:
    try:
        return call_weather_api(latitude, longitude)
    except httpx.TimeoutException as exc:
        raise ToolError("Open-Meteo did not respond in time. Please try again.") from exc

if __name__ == '__main__':
    mcp_server.run("stdio")
