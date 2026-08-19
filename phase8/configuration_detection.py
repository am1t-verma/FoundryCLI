from pathlib import Path

CONFIGURATIOIN_FILES = {
    ".env",
    ".gitignore",
    "pyproject.toml",
    "setup.py",
    "setup.cfg",
    "tox.ini",
    "pytest.ini",
    "config.json",
    "config.yaml",
    "config.yml",
    "docker-compose.yml",
    "Dockerfile"
}

IGNORED_DIRECTORIES = {
    ".venv",
    ".git",
    "__pycache__",
    "node_modules",
}

def detect_configuration_files(path):
    path = Path(path)
    result = []

    for file in path.rglob("*"):
        if not file.is_file():
            continue

        if any(
            part in IGNORED_DIRECTORIES
            for part in file.parts
        ):
            continue

        if file.name in CONFIGURATIOIN_FILES:
            result.append(
                {
                    "name" : file.name,
                    "path" : str(file)
                }
            )

    return result