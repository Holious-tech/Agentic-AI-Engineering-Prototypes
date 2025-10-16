import unittest
from agent_memory import AgentMemory
from multi_agent import Agent

class TestIntegration(unittest.TestCase):
    def test_agent_communication(self):
        memory1 = AgentMemory()
        memory2 = AgentMemory()
        agent1 = Agent("A", memory1)
        agent2 = Agent("B", memory2)
        agent1.communicate("Hello", [agent2])
        self.assertIn("Hello", agent2.memory.retrieve("Hello")[0])

if __name__ == "__main__":
    unittest.main()
