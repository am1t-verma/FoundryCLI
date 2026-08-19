class Tool:
    def __init__(
            self, 
            name, 
            description, 
            permission = None,
            input_schema = None
            ):
        
        self.name = name
        self.description = description
        self.permission = permission
        self.input_schema = input_schema or {}

    def execute(self, arguments):
        raise NotImplementedError

    def get_definition(self):
        return {
            "toolSpec" : {
                "name" : self.name,
                "description" : self.description,
                "inputSchema" : {
                    "json" : {
                        "type" : "object",
                        "properties" : self.input_schema,
                        "required" : list(self.input_schema.keys())
                    }
                }
            }
        }