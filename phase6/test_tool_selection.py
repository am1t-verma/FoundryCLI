from tool_selection import has_tool_call

messages = {
    "role": "assistant",
    "content": [
        {
            "toolUse": {
                "toolUseId": "123",
                "name": "read_file",
                "input": {
                    "path": "main.py"
                }
            }
        }
    ]
}
print(has_tool_call(messages))