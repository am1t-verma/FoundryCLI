from datetime import datetime

from phase4.tool import Tool
from phase4.tool_result import ToolResult

class TimeTool(Tool):
    def __init__(sefl):
        super().__init__(
            "get_time",
            "Get the current local data and time",
            permission = "read"
        )

    def execute(self, arguments):
        current_time = datetime.now().strftime(
            "%d-%m-%Y %H:%M:%S"
        )

        return ToolResult(
            success = True,
            data = current_time
        )