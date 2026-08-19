class ToolCall:
    def __init__(self, name, arguments, tool_use_id=None):
        self.name = name
        self.arguments = arguments
        self.tool_use_id = tool_use_id