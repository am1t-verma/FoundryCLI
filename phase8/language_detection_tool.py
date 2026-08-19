from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))

from phase8.language_detection import detect_languages
from phase4.tool_result import ToolResult

class LanguageDetectionTool:

    name = "detect_languages"
    description = "Detect projgraming language used in a projcet."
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
                                    "project directory to inspect."
                                    "Use '.' for the current project"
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
        data = detect_languages(path)

        return ToolResult(
            success = True,
            data = data,
            error = None
        )