def hello_tool_definition():

    return {
        "toolSpec": {
            "name": "hello",
            "description": "Say hello to a person.",
            "inputSchema": {
                "json": {
                    "type": "object",
                    "properties": {
                        "name": {
                            "type": "string",
                            "description": "The person's name."
                        }
                    },
                    "required": ["name"]
                }
            }
        }
    }