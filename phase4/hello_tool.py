from phase4.tool_result import ToolResult
from phase4.tool import Tool


class HelloTool(Tool):

    def __init__(self):
        super().__init__(
            "hello",
            "Say Hello",
            permission="read",
            input_schema = {
                "name" : {
                    "type" : "string",
                    "description" : "Name of the person to greet"
                }
            }
            )

    def execute(self, arguments):
        name = arguments["name"]

        return ToolResult(
            success=True,
            data=f"Hello {name}"
        )