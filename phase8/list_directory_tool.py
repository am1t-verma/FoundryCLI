from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))

from phase4.tool_result import ToolResult
from phase3.list_files import list_file

class ListDirectoryTool:
    name = "list_directory"
    description = "List files and directories in a path."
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
                                "description" : "Directory path to inspect."
                            }
                        },
                        "required" :["path"]
                    }
                }
            }
        }

    def execute(self, arguments):
        path = arguments["path"]
        data = list_file(path)
        return ToolResult(
            success = True,
            data = data,
            error = None
        )