from abc import ABC, abstractmethod
from typing import Any, Dict
import mcp.types as types

class ToolHandler(ABC):
    @abstractmethod
    def get_name(self) -> str: pass

    @abstractmethod
    def get_description(self) -> str: pass

    @abstractmethod
    def get_input_schema(self) -> Dict[str, Any]: pass

    @abstractmethod
    async def execute(self, arguments: Dict[str, Any]) -> list[types.TextContent]: pass