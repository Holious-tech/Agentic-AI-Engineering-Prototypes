from agent_memory import AgentMemory

class Agent:
    def __init__(self, name, memory: AgentMemory):
        self.name = name
        self.memory = memory

    def communicate(self, message, other_agents):
        self.memory.store(f"{self.name}: {message}")
        for agent in other_agents:
            agent.memory.store(f"Received from {self.name}: {message}")

# Demo
if __name__ == "__main__":
    memory1 = AgentMemory()
    memory2 = AgentMemory()
    agent1 = Agent("AgentA", memory1)
    agent2 = Agent("AgentB", memory2)
    agent1.communicate("Hello, let's collaborate.", [agent2])
    print(agent2.memory.retrieve("Hello"))
