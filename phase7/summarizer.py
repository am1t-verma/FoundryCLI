from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parent.parent))
from phase5.bedrock_client import ask

def summarize_messages(messages):
    summary_prompt = {
        "role" : "user",
        "content" : [
            {
                "text" : (
                    "Summarize the important information from this "
                    "conversation. Keep names, goals, decisions, "
                    "and important facts. Be concise.\n\n"
                    f"Conversation:\n{messages}"
                )
            }
        ]
    }
    response_data = ask(
        [summary_prompt]
    )

    response = response_data["message"]

    summary = ""
    for content in response["content"]:
        if "text" in content:
            summary += content["text"]

    return summary