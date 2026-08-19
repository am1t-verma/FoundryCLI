from pathlib import Path

IGNORED_DIRECTORIES = [
    ".venv",
    ".git",
    "__pycache__",
    "node_modules"
]


def search_code(path, qurey):
    path = Path(path)
    results = []

    for file in path.rglob("*"):
        if any(
            part in IGNORED_DIRECTORIES
            for part in file.parts
        ):
            continue

        if not file.is_file():
            continue

        try:
            content = file.read_text(encoding = "utf-8")

        except (UnicodeDecodeError, PermissionError):
            continue

        for line_number, line in enumerate(
            content.splitlines(),
            start = 1
        ):
            if qurey.lower() in line.lower():
                results.append(
                    {
                        "file" : str(file),
                        "line" : line_number,
                        "text" : line.strip()
                    }
                )

    return results