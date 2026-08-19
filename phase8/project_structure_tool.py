from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))

from phase8.project_structure import build_project_tree
from phase8.project_structure import build_project_structure
from phase4.tool_result import ToolResult

class ProjectStructureTool:

    name = "Project_structure"
    description = "Show the recursive structure of the project."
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
                                "description" : "Project directory to inspect."
                            }
                        },
                        "required" : ["path"]
                    }
                }
            }
        }

    def execute(self, arguments):
        path = arguments["path"]
        data = build_project_tree(path)

        return ToolResult(
            success = True,
            data = data,
            error = None
        )