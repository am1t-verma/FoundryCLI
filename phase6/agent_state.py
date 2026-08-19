class AgentState:
    def __init__(self):
        self.messages = []

        self.task = None
        self.status = "idle"
        self.current_step = None

        self.short_term_memory = {}