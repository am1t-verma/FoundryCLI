from pathlib import Path

def inspect_dir(path):
    path  = Path(path)
    if not path.exists():
        return {"error" : "Path Not Exists !"}
    if not path.is_dir():
        return {"error" : "Path is not Directory !"}

    items = list(path.iterdir())

    return {
        "Path" : str(path),
        "Absolute_path" : str(path.absolute()),
        "Exists" : True,
        "Is Directory" : True,
        "Items_count" : len(items)
    }


result = inspect_dir("dosenotexists")
print(result)