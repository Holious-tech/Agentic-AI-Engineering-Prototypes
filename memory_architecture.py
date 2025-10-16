from agent_memory import AgentMemory

class HierarchicalMemory:
    def __init__(self):
        self.short_term = AgentMemory()
        self.long_term = AgentMemory()

    def add_memory(self, data, is_long_term=False):
        if is_long_term:
            return self.long_term.store(data)
        else:
            return self.short_term.store(data)

    def retrieve(self, query, use_long_term=False, top_k=5):
        if use_long_term:
            return self.long_term.retrieve(query, top_k)
        return self.short_term.retrieve(query, top_k)

# Demo
if __name__ == "__main__":
    h_memory = HierarchicalMemory()
    h_memory.add_memory("Quick task: check weather.", False)
    h_memory.add_memory("Important: Save user data.", True)
    print(h_memory.retrieve("weather"))  # Short-term
    print(h_memory.retrieve("data", use_long_term=True))  # Long-term
