from ast_analysis_tool import ASTAnalysisTool

tool = ASTAnalysisTool()
print(tool.get_definition())

result = tool.execute(
    {
        "path" : "phase4/tool_executor.py"
    }
)

print("\nSUCCESS :", result.success)
print("\nDATA:", result.data)
print("\nERROR :", result.error)