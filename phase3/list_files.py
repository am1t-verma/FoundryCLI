from pathlib import Path
def list_file(path):
    path = Path(path)

    result = []
    for item in path.iterdir():
        if item.is_file():
            result.append({
                "name" : item.name,
                "type" : "file"
            })
        elif item.is_dir():
            result.append({
                "name" : item.name,
                "type" : "directory"
            })



    return result
    

result = list_file('.')
for item in result:
    print(item)