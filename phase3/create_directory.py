from pathlib import Path
# path = Path("Test_folder")
# path.mkdir()

def create_dir(path):
    path = Path(path)
    if path.exists():
        if path.is_dir():
            return {
                "Success" : False,
                "ERROR" : "Directory already exist\'s"
            }

        return {
            "Success" : False,
            "ERROR" : "A file already exist\'s"
        }
    path.mkdir()
    return {
        "Success" : True,
        "Path" : str(path)
    }

result = create_dir("test_folder")
print(result)