from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))

from phase8.dependency_detection import detect_dependencies
from phase4.tool_result import ToolResult

class DependencyDetectionTool:

    name = "detect_dependencies"
    description = "Detect project dependencies from requirement.txt"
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
                                "description" : (
                                    "Project directory containing "
                                    "requirements.txt"
                                )
                            }
                        },
                        "required" : ["path"]

                    }
                }
            }
        }

    def execute(sefl, arguments):
        path = arguments["path"]
        data = detect_dependencies(path)

        return ToolResult(
            success = True,
            data = data,
            error = None
        )