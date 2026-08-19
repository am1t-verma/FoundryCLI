from list_directory_tool import ListDirectoryTool
from project_structure import build_project_structure

tool = ListDirectoryTool()
print(tool.get_definition())
result = tool.execute(
    {
        "path" : "."
    }
)

print("\nRESULT :")
print(result.data)

structure = build_project_structure(result.data)

print("\nPROJECT STRUCTURE :")
print(structure)