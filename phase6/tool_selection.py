def has_tool_call(message):
    for content in message["content"]:
        if "toolUse"  in content:
            return True

    return False

def get_tool_calls(message):
    tool_calls = []
    for content in message["content"]:
        if "toolUse" in content:
            tool_calls.append(
                content["toolUse"]
            )

    return tool_calls