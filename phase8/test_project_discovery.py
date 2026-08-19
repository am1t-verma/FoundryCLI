from list_directory_tool import ListDirectoryTool
from project_discovery import is_project_directory

tool = ListDirectoryTool()
items = tool.execute(
    {
        "path" : "."
    }
)

result = is_project_directory(items.data)
project_info = is_project_directory(items.data)

print("\nPROJECT DISCOVERY :")
print(result)
print(project_info)