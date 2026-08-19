Phase 1: CLI / Process Foundation ✅
CLI / Process Foundation
│
├── CLI basics                         ✅
├── subprocess                         ✅
├── Popen                              ✅
├── stdout / stderr                    ✅
├── Process lifecycle                  ✅
├── Process return codes               ✅
└── Basic terminal interaction         ✅

Phase 2: Command Execution ✅
Command Execution
│
├── Command execution                  ✅
├── Popen execution                    ✅
├── stdout capture                     ✅
├── stderr capture                     ✅
├── Error handling                     ✅
├── Long-running processes             ✅
└── Streaming command output           ✅

Phase 3: Filesystem Foundation ✅
Filesystem Foundation
│
├── File operations                    ✅
├── Directory operations               ✅
├── Path handling                      ✅
├── File reading                       ✅
├── File writing                       ✅
└── Filesystem basics                  ✅

Phase 4: Tool System ✅
Tool System
│
├── Tool abstraction                   ✅
├── Tool base class                    ✅
├── ToolResult                         ✅
├── ToolCall                           ✅
├── Tool Registry                      ✅
├── Tool registration                  ✅
├── Tool lookup                        ✅
├── Tool Executor                      ✅
├── Tool definitions                   ✅
├── Input schemas                      ✅
├── Dynamic tool schemas               ✅
└── Tool execution                     ✅
- We currently demonstrated tools such as:
  -hello
  -get_time
  -run_command

Phase 5: LLM / Bedrock Integration ✅
LLM / Bedrock Integration
│
├── Bedrock client                     ✅
├── Converse API                       ✅
├── Messages                           ✅
├── User messages                      ✅
├── Assistant messages                 ✅
├── ToolUse                            ✅
├── ToolResult                         ✅
├── Tool definitions                   ✅
├── Tool calling                       ✅
├── Multiple tool calls                ✅
└── Final response                     ✅

Phase 6: Agent Loop ✅
Agent Loop
│
├── Agent Loop                         ✅
├── Tool Selection                     ✅
├── Tool Execution                     ✅
├── Observation                        ✅
├── Iteration                          ✅
├── Stop Conditions                    ✅
├── Max Iterations                     ✅
├── Error Recovery                     ✅
├── Retry                              ✅
└── Final Response                     ✅

User
 ↓
Agent
 ↓
LLM
 ↓
Tool Selection
 ↓
ToolCall
 ↓
ToolExecutor
 ↓
Tool
 ↓
ToolResult
 ↓
Observation
 ↓
LLM
 ↓
Another iteration / Final response

Also done following ...
Multiple tools             ✅
Multiple tool calls        ✅
Terminal tool              ✅
Popen streaming            ✅
Tool errors                ✅
Basic approval             ✅

Phase7: Context Management (Pending)
Context Management
│
├── Conversation History               ✅
├── Tool History                       ✅
├── Context Window                     ✅
├── Token Management                   ✅
├── Message Trimming                   ✅
├── Summarization                      ✅
├── Task State                         ✅
├── Short-Term Memory                  ✅
└── Long-Term Memory                   ✅

User
 ↓
Conversation
 ↓
Message History
 ↓
Context Manager
 ↓
Trim / Summarize / Manage
 ↓
LLM

Phase 8: Codebase Intelligence (Pending)
Codebase Intelligence
│
├── Project Discovery                  ✅
├── File Discovery                     ✅
├── Code Search                        ✅
├── Symbol Search                      ✅
├── Project Structure                  ✅
├── Language Detection                 ✅
├── Dependency Detection               ✅
├── Configuration Detection            ✅
└── AST Analysis                       ✅

Flow :
Project
 ↓
Discover
 ↓
Understand structure
 ↓
Find relevant files
 ↓
Search code
 ↓
Understand symbols
 ↓
Agent gets useful context

Phase 9: Planning (Pending)
Planning
│
├── Task Decomposition                 (Pending)
├── Planning                           (Pending)
├── Plan Execution                     (Pending)
├── Dependencies                       (Pending)
├── Progress Tracking                  (Pending)
├── Replanning                         (Pending)
└── Verification                       (Pending)

Flow: 
Complex Task
 ↓
Break into subtasks
 ↓
Create plan
 ↓
Execute
 ↓
Observe
 ↓
Adjust / Replan
 ↓
Complete

Phase 10: Safety & Permissions (Pending)
Safety & Permissions
│
├── Permission System                  🔶 Basic done
├── Command Validation                 (Pending)
├── Tool Restrictions                  (Pending)
├── Path Restrictions                  (Pending)
├── Dangerous Commands                 (Pending)
├── User Confirmation                  🔶 Basic done
└── Destructive Operations             (Pending)

but, Pending

rm / delete protection (Pending)
dangerous command detection(Pending)
path restrictions(Pending)
tool-specific restrictions(Pending)
destructive operation handling(Pending)

Phase 11: Git Integration (Pending)
Git Integration
│
├── Git Status                        (Pending)
├── Git Diff                          (Pending)
├── Git Log                           (Pending)
├── Git Branch                        (Pending)
├── Git Checkout                      (Pending)
├── Git Add                           (Pending)
├── Git Commit                        (Pending)
├── Change Detection                  (Pending)
└── Rollback                          (Pending)

Flow : 
Agent
 ↓
Git tools
 ↓
Repository state
 ↓
Changes
 ↓
Commit / rollback

Phase 12: Verification & Self-Correction (Pending)
Verification & Self-Correction
│
├── Test Execution                    (Pending)
├── Error Detection                   (Pending)
├── Error Diagnosis                   (Pending)
├── Automatic Fix                     (Pending)
├── Retry                             (Pending)
├── Verification                      (Pending)
├── Regression Detection              (Pending)
└── Self-Correction                   (Pending)

Flow: 
Write Code
 ↓
Run Tests
 ↓
Failure
 ↓
Diagnose
 ↓
Fix
 ↓
Run Tests Again
 ↓
Verify

Phase 13: MCP (Pending)
MCP
│
├── MCP Concepts                      (Pending)
├── MCP Client                        (Pending)
├── MCP Server                        (Pending)
├── Tool Discovery                    (Pending)
├── Tool Schemas                      (Pending)
├── Tool Invocation                   (Pending)
├── Resources                         (Pending)
├── Prompts                           (Pending)
└── External Tools                    (Pending)

Flow:
FoundryCLI
 ↓
MCP Client
 ↓
MCP Server
 ↓
External Tools / Resources

Phase 14: Advanced Agent Architecture (Pending)
Advanced Agent Architecture
│
├── Agent Orchestrator                (Pending)
├── Planner Agent                     (Pending)
├── Coder Agent                       (Pending)
├── Tester Agent                      (Pending)
├── Reviewer Agent                    (Pending)
├── Multi-Agent Communication         (Pending)
├── Task Delegation                   (Pending)
├── Agent Coordination                (Pending)
└── Parallel Agents                   (Pending)

Final Direction:
                    Orchestrator
                         │
          ┌──────────────┼──────────────┐
          ↓              ↓              ↓
       Planner          Coder         Tester
          │              │              │
          └──────────────┼──────────────┘
                         ↓
                      Reviewer
                         ↓
                     Verification



FoundryCLI
│
├── CLI
├── Command Executor
├── Filesystem Tools
│
├── Tool System
│
├── LLM
│
├── Agent Loop
│
├── Context / Memory
│      │
│      └── PostgreSQL  ← useful here
│
├── Codebase Intelligence
│      │
│      └── PostgreSQL  ← optional
│
├── Planning
│      │
│      └── PostgreSQL  ← useful
│
└── Git / MCP / Multi-Agent


                         USER
                           │
                           ▼
                    ┌─────────────┐
                    │   CLI/UI    │
                    └──────┬──────┘
                           │
                           ▼
                    ┌─────────────┐
                    │   Agent     │
                    │    Loop     │
                    └──────┬──────┘
                           │
                ┌──────────┴──────────┐
                ▼                     ▼
             Context               Planner
                │                     │
                └──────────┬──────────┘
                           ▼
                          LLM
                           │
                    Tool Decision
                           │
              ┌────────────┼────────────┐
              ▼            ▼            ▼
           Shell         Files         Git
              │            │            │
              ▼            ▼            ▼
        Command Exec   File System   Repository
              │            │            │
              └────────────┼────────────┘
                           ▼
                       Tool Result
                           │
                           ▼
                          LLM
                           │
                     Verify / Retry
                           │
                           ▼
                       Final Answer

asyncio (pending)

AGENT INTELLIGENCE (pending)

├── Tool planning
├── Multi-tool chaining
├── Tool-result grounding
├── Don't invent missing facts
├── Better task decomposition
├── Preserve important tool fields
├── Decide when enough information is available
└── More reliable final responses

Likely topics:
- task decomposition
- tool planning
- multi-tool chaining
- using Tool A result as Tool B input
- deciding which tool to call
- deciding when enough information is available
- grounding final answers in tool results
- preserving important fields from tool results
- preventing unsupported/hallucinated facts
- better final response behavior
- possibly planning/observation/action loop improvements