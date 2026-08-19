from tool_result import ToolResult
from tool import Tool


class HelloTool(Tool):

    def __init__(self):
        super().__init__(
            "hello",
            "Say Hello",
            permission="read"
        )

    def execute(self, arguments):
        name = arguments["name"]

        return ToolResult(
            success=True,
            data=f"Hello {name}"
        )