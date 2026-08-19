from summarizer import summarize_messages

messages = [
    {
        "role": "user",
        "content": [
            {
                "text": "My name is Akul."
            }
        ]
    },
    {
        "role": "assistant",
        "content": [
            {
                "text": "Nice to meet you, Akul."
            }
        ]
    },
    {
        "role": "user",
        "content": [
            {
                "text": "I am building a project called FoundryCLI."
            }
        ]
    },
    {
        "role": "assistant",
        "content": [
            {
                "text": "FoundryCLI sounds like a coding agent project."
            }
        ]
    }
]
summary = summarize_messages(messages)
print("\nSUMMARY :")
print(summary)