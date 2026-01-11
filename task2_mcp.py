from mcp.server.fastmcp import FastMCP
import httpx
from pydantic import BaseModel

mcp = FastMCP("Gemini Supported Bike System")
BASE_URL = "http://localhost:5000"


class CreateRideInput(BaseModel):
    ride_id: str
    km: float

@mcp.tool()
async def create_ride(input: CreateRideInput) -> dict:
    """Create a ride via MCP protocol"""
    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{BASE_URL}/create",
            json={"ride_id": input.ride_id, "user_id": 1, "km": input.km}
        )
        return {"result": str(resp.json())}


class FinishRideInput(BaseModel):
    ride_id: str

@mcp.tool()
async def finish_ride(input: FinishRideInput) -> dict:
    """Finish a ride via MCP protocol"""
    async with httpx.AsyncClient() as client:
        resp = await client.post(
            f"{BASE_URL}/finish",
            json={"ride_id": input.ride_id, "user_id": 1, "km": 0}
        )
        return {"result": str(resp.json())}

if __name__ == "__main__":
    mcp.run()