read_file_schema = {
    "type" : "object",

    "properties" : {
        "path" : {
            "type" : "string",
            "description" : "Path of the file"
        }
    },

    "required" : ["path"]
}

print(read_file_schema)

write_file_schema = {
    "type" : "object",
    "properties" : {
        "path" : {
            "type" : "string",
            "description" : "Path of the file"
        },

        "content" : {
            "type" : "string",
            "description" : "Content of write"
        }
    },
    "required" : [
        "path",
        "content"
    ]
}

print(write_file_schema)