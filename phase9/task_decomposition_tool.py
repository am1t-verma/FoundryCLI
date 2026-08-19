from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))

from phase9.task_decomposition import Task, decompose_task
from phase4.tool_result import ToolResult

class TaskDecompositionTool:
    name = "decompose_task"
    description = "Break a complex task into smaller subtasks"
    permission = "read"

    def get_definition(self):

        return {
            "toolSpec" : {
                "name" : self.name,
                "description" : self.description,
                "inputSchema" : {
                    "json" : {
                        "type" : "object",
                        "properties" : {
                            "task" : {
                                "type" : "string",
                                "description" : "The complex task break into subtask"
                            }
                        },
                        "required" : ["task"]
                    }
                }
            }
        }

    def execute(self, arguments):
        task = Task(arguments["task"])
        task = decompose_task(task)

        subtasks = []

        for subtask in task.subtasks:
            subtasks.append({
                "description" : subtask.description,
                "status" : subtask.status
            })

        return ToolResult(
            success = True,
            data = {
                "task" : task.description,
                "subtasks" : subtasks
            },
            error = None
        )