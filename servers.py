from fastmcp import FastMCP
from fastmcp.utilities.types import Image
from fastmcp.server.providers.openapi import RouteMap, MCPType
from app import app, get_car_poster

mcp = FastMCP.from_fastapi(
    app=app,
    name="CarPulse",
    route_maps=[RouteMap(pattern=r"^/posters$", mcp_type=MCPType.EXCLUDE)],
)

@mcp.tool
def get_car_poster_image(make: str, model: str, year: int, width: int = 800) -> Image:
    """Fetch a car poster by make, model and year (width 200-2000)."""
    r = get_car_poster(make=make, model_name=model, year=year, width=width)
    return Image(data=r.body, format=r.media_type.split("/")[1])

if __name__ == "__main__":
    mcp.run()