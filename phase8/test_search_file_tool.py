from search_files_tool import SearchFilesTool

tool = SearchFilesTool()
print(tool.get_definitin())

result = tool.execute(
    {
        "path" : ".",
        "pattern" : "*.md"
    }
)

print("\nSUCCESS :", result.success)
print("\nDATA :", result.data)
print("\nTotal Files", len(result.data))
print("\nRESULT:", result.error)