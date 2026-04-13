import importlib
import pkgutil
from typing import Any, Dict
from .tool_handler import ToolHandler

class ToolRegistry:
    def __init__(self):
        self._tools: Dict[str, ToolHandler] = {}

    def register_module(self, package_path: str, api_client: Any):
        package = importlib.import_module(package_path)
        
        for name in pkgutil.walk_packages(package.__path__):
            full_module_name = f"{package_path}.{name}"
            module = importlib.import_module(full_module_name)
            
            for attr_name in dir(module):
                attr = getattr(module, attr_name)
                if isinstance(attr, type) and issubclass(attr, ToolHandler) and attr is not ToolHandler:
                    instance = attr(api_client)
                    self._tools[instance.get_name()] = instance

    def get_all(self):
        return self._tools.values()

    def get_tool(self, name: str):
        return self._tools.get(name)