___
# **Agent loop**

                     ┌──────────────────────┐
                     │        AGENT         │
                     │   Understand Task    │
                     └──────────┬───────────┘
                                │
                                ↓
                       Analyze Current State
                                │
                                ↓
                       Decide Next Action
                                │
                                ↓
                            Need a Tool?
                           /            \
                         No              Yes
                         │                │
                         ↓                ↓
                   Final Answer      Tool Registry
                                          │
                                          ↓
                                    Select Tool
                                          │
                                          ↓
                                    Tool System
                                          │
                                          ↓
                                    Execute Tool
                                          │
                                          ↓
                                    Tool Result
                                          │
                                          ↓
                             ┌────────────────────────┐
                             │         AGENT          │
                             │ Analyze Tool Result    │
                             └───────────┬────────────┘
                                         │
                                         ↓
                                  Task Complete?
                                  /           \
                                No             Yes
                                │               │
                                └───────┐       ↓
                                        │   Final Answer
                                        │
                                        ↓
                                  Decide Again
                                        │
                                        └──────────────→


________________________________________
# **Main architecture flow**

                              FOUNDRYCLI
                                  │
                                  ↓
                                AGENT
                                  │
                                  ↓
                           ┌──────────────┐
                           │ TOOL REGISTRY│
                           └──────┬───────┘
                                  │
                           Find / Select Tool
                                  │
                                  ↓
                            TOOL SYSTEM
                                  │
                                  |
                                  |
                                  │
                         ┌────────┴─────────────┐
                         ↓                      ↓
                    FILESYSTEM               COMMAND
                       TOOLS                   TOOL
                         │                      │
              ┌──────────┼─────────┐            │
              ↓          ↓         ↓            ↓
          read_file  write_file  edit_file   run_command
              │          │         │            │
              └──────────┴─────────┘            │
                         │                      │
                         └────────┬─────────────┘
                                  ↓
                              EXECUTION
                                  │
                                  ↓
                             TOOL RESULT
                                  │
                                  ↓
                                AGENT
                                  │
                         ┌────────┴────────┐
                         ↓                 ↓
                    Another Tool       Final Answer
                         │
                         └──────→ TOOL REGISTRY

____

# **Tool Registry**

                       TOOL REGISTRY
                            │
          ┌─────────────────┼─────────────────┐
          ↓                 ↓                 ↓
    Filesystem Tools   Command Tools     Future Tools
          │                 │                 │
          ├── read_file     └── run_command   ├── search
          ├── write_file                      ├── git
          ├── edit_file                       └── web
          └── list_directory

___
# **Complete runtime flow**
``` text
User
 │
 ↓
"Find bug and fix it"
 │
 ↓
Agent
 │
 ├──→ list_directory()
 │          ↓
 │       Result
 │          ↓
 │       Agent
 │
 ├──→ read_file("app.py")
 │          ↓
 │       Result
 │          ↓
 │       Agent
 │
 ├──→ read_file("utils.py")
 │          ↓
 │       Result
 │          ↓
 │       Agent
 │
 ├──→ edit_file("app.py")
 │          ↓
 │       Result
 │          ↓
 │       Agent
 │
 ├──→ run_command("pytest")
 │          ↓
 │       Result
 │          ↓
 │       Agent
 │
 └──→ "Bug fixed."
 ```

                      ┌──────────────────┐
                      │    User Task     │
                      └────────┬─────────┘
                               │
                               ↓
            ┌──────────────────────────────────┐
       ┌──► │         Message History          │
       │    │  [Task + System Prompt + Results]│
       │    └──────────────────┬───────────────┘
       │                       │
       │                       ↓
       │    ┌──────────────────────────────────┐
       │    │            LLM Call              │
       │    │    Perceive → Reason → Plan      │
       │    └──────────────────┬───────────────┘
       │                       │
       │                       ↓
       │                 Tool Needed?
       │                /             \
       │              YES              NO
       │               │               │
       │               ↓               ↓
       │          Execute Tool    Final Answer
       │               │
       │               ↓
       │          Tool Result
       │               │
       └──── Append to Context

      Stop when: max iterations | token budget | no progress

### **Phases 1–4: CLI/process foundation, command execution, filesystem tools, and tool system/registry.**
                 FoundryCLI
                     │
                     ↓
              Basic CLI Foundation
                     │
                     ↓
            Terminal / Commands
                     │
                     ↓
              subprocess / Popen
                     │
                     ↓
             Command Execution
                     │
                     ↓
             Build My Own Tools
                     │
          ┌──────────┼──────────┐
          ↓          ↓          ↓
       Filesystem  Command    Future Tools
          │          │
          ↓          ↓
       read/write  run_command
       edit/list
          │          │
          └────┬─────┘
               ↓
           Tool System
               │
               ↓
          Tool Registry
               │
               ↓
        Register Tools
               │
               ↓
       Available Tools