from dependency_detection_tool import DependencyDetectionTool

tool = DependencyDetectionTool()
print(tool.get_definition())

result = tool.execute(
    {
        "path" : "."
    }
)

print("\nSUCESS :", result.success)
print("\nDATA:", result.data)
print("\nERROR :", result.error)