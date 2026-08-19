from pathlib import Path

IGNORED_DIRECTORIES = {
    ".venv",
    ".git",
    "__pychache__",
    "node_modules"
}

def build_project_tree(path):
    path = Path(path).resolve()

    tree = {
        "name" : path.name,
        "type" : "directory",
        "children" : []
    }

    for item in path.iterdir():
        if item.is_dir():
            if item.name in IGNORED_DIRECTORIES:
                continue
            tree["children"].append(
                build_project_tree(item)
            )

        elif item.is_file():
            tree["children"].append(
                {
                    "name" : item.name,
                    "type" : "file"
                }
            )

    return tree


def build_project_structure(items):

    structure = {
        "directories" : [],
        "files" : []
    }

    for item in items:
        if item["type"] == "directory":
              structure["directories"].append(
                   item["name"]
              )

        elif item["type"] == "file":
          structure["files"].append(
               item["name"]
          )

    return structure