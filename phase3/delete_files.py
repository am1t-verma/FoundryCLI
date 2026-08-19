from pathlib import Path

def del_files(path, confirmed = False):
    path = Path(path)

    if not path.exists():
        return {
            "Success" : False,
            "ERROR" : "File does\'t exist\'s" 
        }
    if not path.is_file():
        return {
            "Success" : False,
            "ERROR" : "Path is not file"
        }

    if path.exists() and not confirmed:
        return {
            'Success' : False,
            "ERROR" : "File exists. Deletion conformation required."
        }
    path.unlink()
    return {
        "Success" : True,
        "Path" : str(path)
    }

result = del_files("output.txt", True)
print(result)