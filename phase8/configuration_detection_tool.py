from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))

from phase8.configuration_detection import detect_configuration_files
from phase4.tool_result import ToolResult

class ConfigurationDetectionTool:

    name = "detect_configuration_files"
    description = "Detect configuration files in a project"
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
                                    "Project directory to inspect."
                                    "Use '.' for the current project."
                                )
                            }
                        },
                        "required" : ["path"]

                    }
                }
            }
        }

    def execute(self, arguments):
        path = arguments["path"]
        data = detect_configuration_files(path)

        return ToolResult(
            success = True,
            data =data,
            error = None
        )