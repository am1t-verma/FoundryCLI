from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parent.parent))
from phase4.tool_call import ToolCall

def parse_tool_calls(message):
    tool_calls = []
    for content in message["content"]:
        if "toolUse" in content:
            tool_use = content["toolUse"]

            tool_call = ToolCall(
                tool_use["name"],
                tool_use["input"],
                tool_use["toolUseId"]
            )
            tool_calls.append(tool_call)
    return tool_calls