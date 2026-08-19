import subprocess
import threading

from phase4.tool import Tool
from phase4.tool_result import ToolResult


class RunCommandTool(Tool):

    def __init__(self):
        super().__init__(
            "run_command",
            "Run a terminal command.",
            permission="execute",
            input_schema={
                "command": {
                    "type": "string",
                    "description": "The terminal command to execute."
                }
            }
        )

    def execute(self, arguments):
        command = arguments["command"]

        process = subprocess.Popen(
            command,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
            )

        stdout_lines = []
        stderr_lines = []

        def read_stdout():
            for line in process.stdout:
                print(line, end = "")
                stdout_lines.append(line)

        def read_stderr():
            for line in process.stderr:
                print(line, end = "")
                stderr_lines.append(line)

        stdout_thread = threading.Thread(target = read_stdout)
        stderr_thread = threading.Thread(target = read_stderr)

        stdout_thread.start()
        stderr_thread.start()

        process.wait()

        stdout_thread.join()
        stderr_thread.join()

        stdout = "".join(stdout_lines)
        stderr = "".join(stderr_lines)

        if process.returncode == 0:
            return ToolResult(
                success=True,
                data=stdout
            )

        return ToolResult(
            success=False,
            error=stderr
        )