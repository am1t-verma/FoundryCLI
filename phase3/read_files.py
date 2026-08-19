from pathlib import Path

def read_files(path):
    path = Path(path)
    if not path.exists():
        return {"ERROR" : "File does\'t exist\'s !"}

    if not path.is_file():
        return {"ERROR" : "Path is not file !"}

    content = path.read_text(encoding = "utf-8")
    return {
        "Path" : str(path),
        "Content" : content
    }

result = read_files("phase2")
print(result)
