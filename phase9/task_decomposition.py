class SubTask:
    def __init__(self, description):
        self.description = description
        self.status = "pending"

class Task:

    def __init__(self, description):
        self.description = description
        self.subtasks = []

def decompose_task(task):
    if "authentication" in task.description.lower():

        task.subtasks = [
            SubTask("Understand the existing project"),
            SubTask("Find authentication-related files"),
            SubTask("Implement authentication"),
            SubTask("Test authentication"),
            SubTask("Verify the result")
        ]

    elif "bug" in task.description.lower():

        task.subtasks = [
            SubTask("Understand the project"),
            SubTask("Find the source of the bug"),
            SubTask("Fix the bug"),
            SubTask("Run tests"),
            SubTask("Verify the fix")
        ]

    else:

        task.subtasks = [
            SubTask("Understand the project"),
            SubTask("Find relevant files"),
            SubTask("Complete the requested work"),
            SubTask("Verify the result")
        ]

    return task