from phase8.symbol_search import search_symbols
from phase4.tool_result import ToolResult

class SearchSymbolTool:

    name = "search_symbols"
    description = "Find Python class or function definitions."
    permission = "execute"

    def get_definition(self):
        return {
            "toolSpec" : {
                "name" : self.name,
                "description" : self.description,
                "inputSchema" : {
                    "json" : {
                        "type" : "object",
                        "properties" : {
                            "path" : {
                                "type" : "string",
                                "description" : "Directory to search in."
                            },
                            "symbol" : {
                                "type" : "string",
                                "description" : "Class or function name to find."
                            }
                        },
                        "required" : [
                            "path",
                            "symbol"
                        ]
                    }
                }
            }
        }

    def execute(self, arguments):

        path = arguments["path"]
        symbol = arguments["symbol"]

        data = search_symbols(
            path,
            symbol
        )

        return ToolResult(
            success = True,
            data = data,
            error = None
        )