from tool_call import ToolCall
call = ToolCall(
    "hello",
    {
        "name" : "Amit"
    }
)

print(call.name)
print(call.arguments)