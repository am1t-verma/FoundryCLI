import json
from pathlib import Path

class LongTermMemory:
    def __init__(self, file_path = "memory.json"):
        self.file_path = Path(file_path)

    def save(self, key, value):
        memory = self.load()
        memory[key] = value

        with open(self.file_path, "w") as file:
            json.dump(memory, file, indent = 4)

    def get(self, key):
        memory = self.load()
        return memory.get(key)

    def load(self):
        if not self.file_path.exists():
            return {}

        with open(self.file_path, "r") as file:
            return json.load(file)