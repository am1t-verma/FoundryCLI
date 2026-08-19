from list_directory_tool import ListDirectoryTool
from project_structure import build_project_structure

tool = ListDirectoryTool()

result = tool.execute(
    {
        "path" : "."
    }
)

structure = build_project_structure(
    result.data
)

print("PROJECT STRUCTURE")
print(structure)