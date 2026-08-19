import boto3

client = boto3.client(
    "bedrock-runtime",
    region_name = "us-east-1"
)

model_id = "moonshotai.kimi-k2.5"
# response = client.converse(
#     modelId = model_id,
#     messages = [
#         {
#             "role" : "user",
#             "content" : [{
#                 "text" : "Say hello in one sentence."
#         }]
#         }
#     ]
# )
# result = response["output"]["message"]["content"][0]["text"]
# print(result)

def ask(messages, tools=None):
    request = {
        "modelId" : model_id,
        "messages" : messages
    }

    if tools:
        request["toolConfig"] = {"tools" : tools}

    response = client.converse(**request)

    return {
        "message" : response["output"]["message"],
        "usage" : response["usage"]
    }