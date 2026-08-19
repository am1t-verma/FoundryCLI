from long_term_memory import LongTermMemory

memory = LongTermMemory(
    "test_memory.json"
)

memory.save(
    "project_name",
    "FoundryCLI"
)
memory.save(
    "language",
    "Python"
)
memory.save(
    "author",
    "Akul"
)

print("Project :", memory.get("project_name"))
print("Language :", memory.get("language"))
print("Author :", memory.get("author"))

print("\nAll memory")
print(memory.load())