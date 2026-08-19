from pathlib import Path

def safe_path(project_root, user_path):
    project_root = Path(project_root).resolve()
    target = Path(project_root/user_path).resolve()

    if not target.is_relative_to(project_root):
        raise ValueError ("Path is outside of project root")

    return target

project_root = "E:/FounderyCLI"
print(safe_path(project_root, "../secret.txt"))