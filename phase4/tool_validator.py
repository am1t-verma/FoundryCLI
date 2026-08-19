class ToolValidator:
    def __init__(self, registry):
        self.registry = registry

    def validate_tool(self, tool_name):
        tool = self.registry.get(tool_name)

        if tool is None:
            return {
                "valid" : False,
                "error" : f"Tool '{tool_name}' not found"
            }

        return {
            "valid" : True
        }

    def validate_arguments(self, tool, arguments):
        for name in tool.parameters:
            if name not in arguments:
                return {
                    "valid" : False,
                    "error" : f"Missing argument : {name}"
                }
        return {
            "valid" : True
        }