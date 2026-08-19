from agent_state import AgentState
state = AgentState()

state.messages.append(
    {
        "role" : "user",
        "content" : "read main.py"
    }
)

print(state.messages)