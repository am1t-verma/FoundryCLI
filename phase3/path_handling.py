from pathlib import Path

def resolve_path(path):
    path = Path(path)
    return {
        "Input" : str(path),
        "absolute" : str(path.absolute()),\
        "resolve" : str(path.resolve()),
        "name" : path.name,
        "stem" : path.stem,
        "suffex" : path.suffix,
        "parent" : str(path.parent)
    }

result = resolve_path("demo.py")
print(result)