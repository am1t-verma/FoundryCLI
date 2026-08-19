from symbol_search import search_symbols

results = search_symbols(
    ".",
    "ToolExecutor"
)

print("Matches :", len(results))

for result in results:
    print(result)