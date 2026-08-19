from pathlib import Path

def discover_project_root():
    return Path.cwd()

PROJECT_MARKERS = {
    ".git",
    "requirements.txt",
    "pyproject.toml",
    "package.json"
}

def is_project_directory(items):
    names = {
        item["name"]
        for item in items
    }

    found_markers = names.intersection(PROJECT_MARKERS)

    return {
        "is_project" : bool(found_markers),
        "markers" : list(found_markers)
    }