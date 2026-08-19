from pathlib import Path

def search_files(path, pattern):
    path = Path(path)

    if not path.exists():
        return {
            "Success" : False,
            "ERROR" : "Path does not exist"
        }
    if not path.is_dir():
        return {
            "Success" : False,
            "ERROR" : "Path is not a directory"
        }

    result = []
    for i in path.rglob(pattern):
        if i.is_file():
            result.append(str(i.resolve()))

    return {
        "Success" : True,
        "Result" : result
    }
result = search_files(".", "*")
print(result)