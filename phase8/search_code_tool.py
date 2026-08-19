from phase8.code_search import search_code
from phase4.tool_result import ToolResult

class SearchCodeTool:

    name = "search_code"
    description = "Search for text inside files in the project"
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
                                "description" : "Directory to search in "
                            },
                            "query" : {
                                "type" : "string",
                                "description" : "Text to search for."
                            }
                        },
                        "required" : [
                            "path",
                            "query"
                        ]
                    }
                }
            }
        }

    def execute(self, arguments):
        path = arguments["path"]
        query = arguments["query"]

        data = search_code(
            path,
            query
        )

        return ToolResult(
            success = True,
            data = data,
            error = None
        )