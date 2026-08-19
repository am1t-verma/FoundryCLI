def trim_messages(messages, max_messages):
    if len(messages) <= max_messages:
        return messages
    return messages[-max_messages:]