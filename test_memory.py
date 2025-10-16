import unittest
from agent_memory import AgentMemory

class TestAgentMemory(unittest.TestCase):
    def test_store_and_retrieve(self):
        memory = AgentMemory()
        idx = memory.store("Test data")
        results = memory.retrieve("Test")
        self.assertIn("Test data", results)

if __name__ == "__main__":
    unittest.main()
