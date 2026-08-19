from task_decomposition_tool import TaskDecompositionTool

tool = TaskDecompositionTool()

tasks = [
    "add authentication to my project",
    "fix a bug in my project"
]

for task in tasks:
    print("\n============================")
    print("TASK :", task)

    result = tool.execute({
        "task" : task
    })

    print("\nSUCCESS :")
    print(result.success)

    print("\nDATA :")
    print(result.data)

    print("\nERROR:")
    print(result.error)