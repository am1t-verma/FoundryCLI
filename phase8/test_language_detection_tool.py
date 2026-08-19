from language_detection_tool import LanguageDetectionTool

tool = LanguageDetectionTool()
print(tool.get_definition())

result = tool.execute(
    {
        "path" : "."
    }
)

print("\nSUCCESS :", result.success)
print("\nDATA :", result.data)
print("\nERROR :", result.error)