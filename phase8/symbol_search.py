from difflib import SequenceMatcher
from pathlib import Path

def is_close_match(actual, requested):
    ratio = SequenceMatcher(
        None,
        actual.lower(),
        requested.lower()
    ).ratio()

    return ratio >= .8

def search_symbols(path, symbol):
    path = Path(path)
    results = []

    for file in path.rglob("*.py"):
        if any(
            part in {
                ".venv",
                ".git",
                "__pycache__",
                "node_modules"
            }
            for part in file.parts
        ):
            continue

        try:
            lines = file.read_text(encoding = "utf-8").splitlines()

        except (UnicodeDecodeError, PermissionError):
            continue

        for line_number, line in enumerate(
            lines,
            start = 1
        ):
            stripped = line.strip()

            if stripped.startswith("class "):
                class_name = stripped[
                    len("class "):
                ].split("(")[0].split(":")[0].strip()

                if is_close_match(
                    class_name,
                    symbol
                ):
                    results.append(
                        {
                            "type" : "class",
                            "name" : symbol,
                            "file" : str(file),
                            "line" : line_number,
                            "text" : stripped
                        }
                    )

            elif stripped.startswith("def "):

                function_name = stripped[
                    len("def "):
                    ].split("(")[0].strip()

                if is_close_match(
                    function_name,
                    symbol
                ):

                    results.append(
                        {
                            "type" : "function",
                            "name" : symbol,
                            "file" : str(file),
                            "line" : line_number,
                            "text" : stripped
                        }
                    )

    return results