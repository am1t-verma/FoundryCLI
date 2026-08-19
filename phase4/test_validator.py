from tool_registry import ToolRegistry
from test_tool import HelloTool
from tool_validator import ToolValidator

registry = ToolRegistry()
registry.register(HelloTool())
validator = ToolValidator(registry)

print(
    validator.validate_tool('hello')
)

print(validator.validate_tool("unknown"))