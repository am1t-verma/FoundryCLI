from tool_registry import ToolRegistry
from test_tool  import HelloTool

registry = ToolRegistry()
hello_tool = HelloTool()

registry.register(hello_tool)

tools = registry.list_tools()

for tool in tools:
    print(tool.name)
# print(tool)