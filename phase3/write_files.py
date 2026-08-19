from pathlib import Path
path = Path("output.txt")
path.write_text(
    "Hello from FounderyCLI",
    encoding = "utf-8"
)

def write_files(path, content, overwrite = False):
    path = Path(path)


    if path.exists() and not overwrite:
        return {
            "Success" : False,
            "ERROR" : "File exists. Overwrite conformation required."
        }
    path.write_text(
        content,
        encoding='utf-8'
    )

    return {
        "Path" : path,
        "Success" : True
    }

result = write_files(
    "output.txt",
    "i write_file function",
    True
)

print(result)