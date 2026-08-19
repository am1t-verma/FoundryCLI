from pathlib import Path

LANGUAGE_EXTENSIONS = {
    ".py": "Python",
    ".js": "JavaScript",
    ".ts": "TypeScript",
    ".java": "Java",
    ".cpp": "C++",
    ".c": "C",
    ".cs": "C#",
    ".go": "Go",
    ".rs": "Rust"
}

IGNORED_DIRECTORIES = {
    ".venv",
    ".git",
    "__pycache__",
    "node_modules",
}

def detect_languages(path):
    path = Path(path).resolve()

    counts = {}

    for file in path.rglob("*"):
        if not file.is_file():
            continue

        if any(
            part in IGNORED_DIRECTORIES
            for part in file.parts
        ):
            continue

        language = LANGUAGE_EXTENSIONS.get(file.suffix.lower())

        if language:
            counts[language] = (counts.get(language, 0) + 1)
        
    return counts