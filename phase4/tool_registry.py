class ToolRegistry:
    def __init__(self):
        self.tools = {}

    def register(self, tool):
        if tool.name in self.tools:
            raise ValueError(
                f"Tool '{tool.name}' is already registered"
            )

        self.tools[tool.name] = tool

    def get(self, name):
        return self.tools.get(name)

    def list_tools(self):
        return list(self.tools.values())

    def get_tool_definitions(self):
        definition = []
        for tool in self.tools.values():
            definition.append(
                tool.get_definition()
            )

        return definition