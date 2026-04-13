import os
import mcp.types as types
from mcp.server import Server
from infra.client import ClientAPI 
from tools.registry import ToolRegistry

API_BASE_URL = os.getenv("API_BASE_URL")
API_TOKEN = os.getenv("API_TOKEN")

client = ClientAPI(base_url=API_BASE_URL, token=API_TOKEN)
registry = ToolRegistry()

registry.register_module("tools.implementations", client)

mcp = Server("mcp-server")

@mcp.list_tools()
async def list_tools():
    return [
        types.Tool(
            name=t.get_name(),
            description=t.get_description(),
            inputSchema=t.get_input_schema()
        ) for t in registry.get_all()
    ]

@mcp.call_tool()
async def call_tool(name: str, arguments: dict):
    tool = registry.get_tool(name)
    
    if not tool:
        raise ValueError(f"'{name}' not found")
    
    return await tool.execute(arguments)