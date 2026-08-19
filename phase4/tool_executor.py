from phase4.tool_result import ToolResult


class ToolExecutor:

    def __init__(self, registry):
        self.registry = registry

    def execute(self, tool_call):
        tool = self.registry.get(tool_call.name)

        if tool is None:
            return ToolResult(
                success=False,
                error=f"Tool '{tool_call.name}' not found"
            )

        if tool.permission == "execute":
            approval = input(
                f"Allow tool '{tool.name}' to execute ? (y/n): "
            )

            if approval.lower() != "y" :
                return ToolResult(
                    success = False,
                    error = "Tool execution denied by user."
                )
            
        try:
            return tool.execute(tool_call.arguments)

        except Exception as error:
            return ToolResult(
                success=False,
                error=str(error)
            )