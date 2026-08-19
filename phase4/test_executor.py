from tool_registry import ToolRegistry
from test_tool import HelloTool
from tool_executor import ToolExecutor
from tool_call import ToolCall

registry = ToolRegistry()
registry.register(HelloTool())

executor = ToolExecutor(registry)

call = ToolCall(
    "hello",
    {
        "name" : "Amit"
    }
)

result = executor.execute(call)
print(result.success)
print(result.data)
print(result.error)