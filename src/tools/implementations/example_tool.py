from ..tool_handler import ToolHandler
import mcp.types as types

class ExampleTool(ToolHandler):
    def get_name(self) -> str: return "example_tool"
    
    def get_description(self) -> str: return "Example tool description"

    def get_input_schema(self) -> dict: 
        return {
            "type": "object", 
            "properties": {
                "param": {
                    "type": "string",
                    "description": "param description"
                    }
                }
            }

    async def execute(self, arguments: dict) -> list[types.TextContent]:
        data = await self.api_client.request("GET", f"/api/{arguments['param']}")
        return [types.TextContent(type="text", text=f"{data}")]