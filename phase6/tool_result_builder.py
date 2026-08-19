def build_tool_result(tool_call, result):
    return {
        "toolResult": {
            "toolUseId": tool_call.tool_use_id,
            "content": [
                {
                    "text": str(result)
                }
            ]
        }
    }