from token_counter import count_messages_tokens

messages = [
    {
        "role" : "user",
        "content" : [
            {
                "text" : "My name Alex"
            }
        ]
    },
    {
        "role" : "assistant",
        "content" : [
            {
                "text" : "nice to meet you, Alex"
            }
        ]
    }
]

tokens = count_messages_tokens(messages)
print("Estimated tokens :", tokens)