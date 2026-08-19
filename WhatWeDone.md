FoundryCLI Project Handoff Summary
1. Ultimate Goal

We are building FoundryCLI, a learning-focused Claude Code / Codex-style AI coding agent from scratch.

The goal is not to immediately make a perfect clone. We are building it phase by phase, learning the underlying concepts and connecting them together.

Current philosophy:

Learn concept
   ↓
Build simple version
   ↓
Test it
   ↓
Connect it to Agent
   ↓
Improve later

We intentionally don't over-engineer early phases.

2. Completed Phases
Phase 1 — CLI / Process Foundation       ✅
Phase 2 — Command Execution              ✅
Phase 3 — Filesystem Foundation          ✅
Phase 4 — Tool System                    ✅
Phase 5 — LLM / Bedrock Integration      ✅
Phase 6 — Agent Loop                     ✅
Phase 7 — Tool-Using Agent               ✅

Note: Earlier summaries may have used different phase names. The important current state is that Phases 1–7 are completed, and we are about to start Phase 8.

3. Phase 1 — Process Foundation

Learned and implemented Python subprocess fundamentals.

Important concepts:

subprocess
Popen
stdout
stderr
returncode
process lifecycle
reading process output
threading for stdout/stderr

We experimented with commands such as:

dir
ls

and learned Windows/Linux command differences.

4. Phase 2 — Command Execution

Built the command execution foundation around Popen.

Important learning:

command
   ↓
Popen
   ↓
stdout / stderr
   ↓
process result

Later this became the foundation for the Agent's run_command tool.

5. Phase 3 — Filesystem Foundation

Filesystem functionality was explored/built before the Agent system.

This will become important again in Phase 8, where filesystem capabilities will be exposed as proper Agent tools.

6. Phase 4 — Tool System

Built the basic tool architecture.

Base Tool

Conceptually:

class Tool:
    ...
    def execute(self, arguments):
        raise NotImplementedError

Each tool provides:

name
description
permission
input_schema
execute()
ToolResult
class ToolResult:


    def __init__(self, success, data=None, error=None):
        self.success = success
        self.data = data
        self.error = error
ToolCall
class ToolCall:


    def __init__(self, name, arguments):
        self.name = name
        self.arguments = arguments

The actual implementation also carries the Bedrock toolUseId.

ToolRegistry

Responsible for:

register tool
get tool
list tools
get tool definitions
ToolExecutor

Responsible for:

ToolCall
   ↓
Registry
   ↓
find Tool
   ↓
permission check
   ↓
tool.execute()
   ↓
ToolResult
7. Phase 5 — LLM Integration

Connected the project to Amazon Bedrock using the Converse API.

The important Bedrock message structure we learned:

User
{
    "role": "user",
    "content": [
        {
            "text": "..."
        }
    ]
}
Assistant tool call
{
    "role": "assistant",
    "content": [
        {
            "toolUse": {
                "toolUseId": "...",
                "name": "...",
                "input": {...}
            }
        }
    ]
}
Tool result
{
    "role": "user",
    "content": [
        {
            "toolResult": {
                "toolUseId": "...",
                "content": [
                    {
                        "text": "..."
                    }
                ]
            }
        }
    ]
}

Important debugging lessons:

content must be a list of blocks.
toolResult must be exactly spelled toolResult.
toolUseId must match the original tool call.
Multiple tool results can exist inside one user message.
Don't accidentally create nested lists inside content.
8. Phase 6 — Agent Loop

Built the basic Agent loop.

Concept:

User
 ↓
Agent
 ↓
LLM
 ↓
Does LLM request tool?
 ├── No → final response
 │
 └── Yes
       ↓
   ToolExecutor
       ↓
   ToolResult
       ↓
   Agent
       ↓
   LLM again

The Agent keeps iterating until the model produces a normal final response.

We also implemented handling for multiple tool calls in a single model response.

Example:

hello
+
get_time

Both can execute in one iteration.

9. Phase 7 — Completed

Phase 7 is now officially complete.

We tested the full Agent + Tool architecture.

Tools currently demonstrated
hello

Example:

hello(name="Amit")

returns:

Hello Amit
get_time

Returns current date/time.

run_command

Executes terminal commands using Popen.

10. run_command Implementation

The final run_command tool uses:

Popen
 ↓
stdout thread
stderr thread
 ↓
continuous line/chunk reading
 ↓
collect output
 ↓
ToolResult

We specifically learned the difference between:

process.wait()

and:

thread.join()

The correct order is essentially:

start stdout thread
start stderr thread
       ↓
process.wait()
       ↓
stdout_thread.join()
stderr_thread.join()
       ↓
collect stdout/stderr
       ↓
ToolResult

The terminal output streams live to the user while the final complete output is collected for the LLM.

11. Error Handling

Tool failures are represented as:

ToolResult(
    success=False,
    error="..."
)

The Agent sends meaningful error information back to Bedrock rather than just:

None

So:

Tool failure
   ↓
ToolResult(False, error)
   ↓
Bedrock
   ↓
Agent can understand/recover
12. Permission / Approval

Tools have a permission field.

For example:

hello
permission = read

and:

run_command
permission = execute

ToolExecutor currently asks for approval for execution-type tools:

Allow tool 'run_command' to execute? (y/n):

Then:

y → execute
n → ToolResult failure

This is only a basic approval mechanism for learning. A proper CLI approval UI can come later.

13. Final Phase 7 Test

Successfully tested:

User:
Say hello to Amit and then tell me the current time.

Bedrock selected:

hello
get_time

Both executed:

Hello Amit
14-08-2026 21:05:16

Then Bedrock produced the final answer.

So the complete architecture is now:

                         USER
                           │
                           ↓
                         AGENT
                           │
                           ↓
                         LLM
                           │
                     toolUse request
                           │
                           ↓
                    TOOL REGISTRY
                           │
                           ↓
                    TOOL EXECUTOR
                           │
                ┌──────────┴──────────┐
                ↓                     ↓
             hello              run_command
                                      │
                                    Popen
                                      │
                              stdout / stderr
                                      │
                                      ↓
                                 ToolResult
                └──────────┬──────────┘
                           ↓
                         AGENT
                           ↓
                          LLM
                           ↓
                     FINAL ANSWER
14. Important Debugging Lessons Already Learned
Python imports

Because we run from project root:

python phase6/test_agent.py

we use imports like:

from phase4.tool_result import ToolResult

rather than assuming the phase directory itself is the import root.

File naming matters

We had:

run_comand_tool.py

versus:

run_command_tool.py

This caused a ridiculous amount of debugging.

The file is now:

phase4/run_command_tool.py
Tool method overriding

The base:

Tool.execute()

raises:

NotImplementedError

Each concrete tool must override it.

Threads

Starting a thread doesn't mean it has finished.

Use:

thread.start()

to start it.

Use:

thread.join()

to wait for it.

15. Current Project Architecture

Current approximate structure:

FoundryCLI/
│
├── phase1/
│
├── phase2/
│
├── phase3/
│
├── phase4/
│   ├── tool.py
│   ├── tool_result.py
│   ├── tool_registry.py
│   ├── tool_executor.py
│   ├── hello_tool.py
│   ├── get_time_tool.py
│   └── run_command_tool.py
│
├── phase5/
│   └── bedrock_client.py
│
├── phase6/
│   ├── agent.py
│   ├── agent_state.py
│   ├── tool_call_parser.py
│   ├── tool_selection.py
│   └── test_agent.py
│
├── .venv/
└── ...

Exact filenames may have evolved during the debugging, but this is the current conceptual structure.

16. What Remains
Phase 8 — Filesystem / Codebase Intelligence

This is the next phase.

The first goal is to expose filesystem capabilities as proper Agent tools.

Start simple.

8.1 list_directory

Agent can request:

list_directory(path=".")

Architecture:

Agent
 ↓
list_directory tool
 ↓
filesystem
 ↓
ToolResult
 ↓
LLM
8.2 read_file
read_file(path="main.py")

The Agent can inspect source code.

8.3 write_file
write_file(
    path="test.py",
    content="..."
)

This should use the permission/approval system because it modifies files.

8.4 Filesystem errors

Handle:

file doesn't exist
directory doesn't exist
permission denied
invalid path

through ToolResult.

8.5 Connect the filesystem tools to Registry

Instead of hardcoding tools inside Agent:

ToolRegistry
 ├── hello
 ├── get_time
 ├── run_command
 ├── list_directory
 ├── read_file
 └── write_file
8.6 Test multi-step filesystem work

Eventually:

User:
Inspect main.py and tell me what it does.


Agent
 ↓
list_directory / read_file
 ↓
ToolResult
 ↓
LLM
 ↓
answer

Then:

User:
Create a file containing X.


Agent
 ↓
write_file
 ↓
approval
 ↓
ToolResult
 ↓
final response