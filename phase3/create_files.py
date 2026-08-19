from pathlib import Path

def create_file(path):
    path = Path(path)
    if path.exists():
        return {
            "Success" : False,
            "ERROR" : "File already exist\'s"
        }
    
    path.touch()
    return {
        "Success" : True,
        "Path" : str(path)
    }

result = create_file("new_one.txt")
print(result)