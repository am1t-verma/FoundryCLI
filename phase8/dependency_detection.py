from pathlib import Path

def detect_dependencies(path):
    path = Path(path).resolve()

    requirements_file = path / "requirements.txt"

    if not requirements_file.exists():
        return []

    dependencies = []

    lines = requirements_file.read_text(encoding = "utf-8").splitlines()

    for line in lines:
        line = line.strip()
        if not line:
            continue

        if line.startswith("#"):
            continue

        dependencies.append(line)

    return dependencies