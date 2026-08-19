from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))
from phase3.search_files import search_files
from phase4.tool_result import ToolResult

class SearchFilesTool:
    name = "search_files"
    description = "Search recursively for files matching a pattern."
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
                                "description" : "Directory to serach in."
                            },
                            "pattern" : {
                                "type" : "string",
                                "description" : "Files pattern such as *.py or *.md or *"
                            }
                        },
                        "required" : [
                            "path",
                            "pattern"
                        ]
                    }
                }
            }
        }

    def execute(self, arguments):
        path = arguments["path"]
        pattern = arguments["pattern"]

        result = search_files(
            path,
            pattern
        )

        if not result["Success"]:
            return ToolResult(
                success = False,
                data = None,
                error = result["Error"]
            )

        return ToolResult (
            success = True,
            data = result["Result"],
            error = None
        )