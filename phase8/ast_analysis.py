import ast
from pathlib import Path

def analyze_python_file(path):
    path = Path(path).resolve()

    source = path.read_text(encoding = "utf-8")

    tree = ast.parse(source)

    result = {
        "file" : str(path),
        "classes" : [],
        "functions" : []
    }

    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            result["classes"].append(
                {
                    "name" : node.name,
                    "line" : node.lineno
                }
            )

        elif isinstance(node, ast.FunctionDef):
            result["functions"].append(
                {
                    "name" : node.name,
                    "line" : node.lineno
                }
            )
    return result