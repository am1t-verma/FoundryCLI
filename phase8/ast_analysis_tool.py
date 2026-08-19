from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))

from phase8.ast_analysis import analyze_python_file
from phase4.tool_result import ToolResult

class ASTAnalysisTool:

    name = "analyze_python_file"
    description = "Analyze the structure of a Python file using AST."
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
                                "description" : "Path to the Python file to analyze."
                            }
                        },
                        "required" : ["path"]
                    }
                }
            }
        }

    def execute(self, arguments):
        path = arguments["path"]
        data = analyze_python_file(path)

        return ToolResult(
            success = True,
            data = data,
            error = None
        )