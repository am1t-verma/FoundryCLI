from code_search import search_code

results = search_code(
    ".",
    "ToolExecutor"
)

print("Matches :", len(results))

for result in results[:10]:
    print(result)