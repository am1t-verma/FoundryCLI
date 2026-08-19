from agent_state import AgentState
from agent import Agent
from phase4.hello_tool import HelloTool
from phase4.tool_registry import ToolRegistry
from phase4.tool_executor import ToolExecutor
from phase4.time_tool import TimeTool
from phase4.run_command_tool import RunCommandTool
from phase7.long_term_memory import LongTermMemory
from phase8.list_directory_tool import ListDirectoryTool
from phase8.search_files_tool import SearchFilesTool
from phase8.search_code_tool import SearchCodeTool
from phase8.search_symbol_tool import SearchSymbolTool
from phase8.project_structure_tool import ProjectStructureTool
from phase8.list_directory_tool import ListDirectoryTool
from phase8.language_detection_tool import LanguageDetectionTool
from phase8.dependency_detection_tool import DependencyDetectionTool
from phase8.configuration_detection_tool import ConfigurationDetectionTool
from phase8.ast_analysis_tool import ASTAnalysisTool
from phase9.task_decomposition_tool import TaskDecompositionTool


state = AgentState()
registry = ToolRegistry()

hello_tool = HelloTool()
run_command_tool = RunCommandTool()
time_tool = TimeTool()
list_directory_tool = ListDirectoryTool()
search_file_tool = SearchFilesTool()
search_code_tool = SearchCodeTool()
search_symbol_tool = SearchSymbolTool()
project_structure_tool = ProjectStructureTool()
language_detection_tool = LanguageDetectionTool()
dependency_detection_tool = DependencyDetectionTool()
configuration_detection_tool = ConfigurationDetectionTool()
ast_analysis_tool = ASTAnalysisTool()
task_decomposition_tool = TaskDecompositionTool()

registry.register(hello_tool)
registry.register(run_command_tool)
registry.register(time_tool)
registry.register(list_directory_tool)
registry.register(search_file_tool)
registry.register(search_code_tool)
registry.register(search_symbol_tool)
registry.register(project_structure_tool)
registry.register(language_detection_tool)
registry.register(dependency_detection_tool)
registry.register(configuration_detection_tool)
registry.register(ast_analysis_tool)
registry.register(task_decomposition_tool)

print(registry.get_tool_definitions())
executor = ToolExecutor(registry)

# state.messages.append(
#     {
#         "role" : "user",
#         "content" : [{
#             "text" : "My name is Akul."
#         }]
#     }
# )
long_term_memory = LongTermMemory("test_memory.json")
agent = Agent(state, 
              registry,
              executor,
              long_term_memory
)

state.short_term_memory["user_name"] = "Akul"
state.short_term_memory["project"] = "FoundryCLI"

print("\n--- SHORT-TERM MEMORY ---")
print(state.short_term_memory)

print("\nLONG-TERM MEMORY:")
print(agent.long_term_memory.load())

# state.task = "Say hello to akul"
# state.status = "in_progress"
# state.current_step = "Greeting the user"

# print("\nTASK STATE:")
# print("Task:", state.task)
# print("Status:", state.status)
# print("Current step:", state.current_step)


agent.max_context_messages = 5
agent.max_context_tokens = 20
agent.max_history_messages = 4
agent.summary_trigger_messages = 2

print("\n--- TURN 1 ---")
agent.run("Break this task into smaller steps: add authentication to my project")

print("\nMessages after Turn 1:")
print(state.messages)

# print("\n--- Turn 2 ---")
# agent.run("Find where ToolExecutor is defined in the project.")

# print("\nMessages after Turn 2:")
# print(state.messages)

# print("\nFINAL TASK STATE:")
# print("Task:", state.task)
# print("Status:", state.status)
# print("Current step:", state.current_step)