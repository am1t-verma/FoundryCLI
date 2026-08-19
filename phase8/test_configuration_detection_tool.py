from configuration_detection_tool import ConfigurationDetectionTool

tool = ConfigurationDetectionTool()
print(tool.get_definition())

result = tool.execute(
    {
        "path" : "."
    }
)

print("\nSUCCESS :", result.success)
print("\nDATA:", result.data)
print("\nERROR :", result.error)