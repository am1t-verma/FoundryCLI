from messages_trimmer import trim_messages
messages = [
    "messages 1",
    "messages 2",
    "messages 3",
    "messages 4",
    "messages 5",
    "messages 6",
    "messages 7",
    "messages 8",
]

trimmed = trim_messages(messages, max_messages=5)

print("Original :", messages)
print("Trimmed :", trimmed)