def estimate_token(text):
    return len(text) / 4

def count_messages_tokens(messages):
    total_token = 0
    for message in messages:
        for content in message.get("content", []):
            if "text" in content:
                total_token += estimate_token(
                    content["text"]
                )

    return total_token