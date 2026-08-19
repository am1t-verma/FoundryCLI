from tool_call_parser import parse_tool_call
message = {
    "role": "assistant",
    "content": [
        {
            "toolUse": {
                "toolUseId": "123",
                "name": "hello",
                "input": {
                    "name": "Amit"
                }
            }
        }
    ]
}

call = parse_tool_call(message)

print(call.name)
print(call.arguments)