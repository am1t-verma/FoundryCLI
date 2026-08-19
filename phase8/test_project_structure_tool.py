from project_structure_tool import ProjectStructureTool

tool = ProjectStructureTool()
print(tool.get_definition())

result = tool.execute(
    {
        "path" : "."
    }
)

print("\nSUCCESS :", result.success)
print("\nERROR :", result.error)

print("\nPROJECT TREE :")
print(result.data)