from fastmcp import FastMCP 
from app import app 

mcp=FastMCP.from_fastapi(
    app=app,
    name="car price prediction and recomendation engine"
)