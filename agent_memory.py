import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

class AgentMemory:
    def __init__(self, embedding_model='all-MiniLM-L6-v2'):
        self.model = SentenceTransformer(embedding_model)
        self.index = faiss.IndexFlatL2(384)  # For 384-dim embeddings
        self.memories = []

    def store(self, data):
        embedding = self.model.encode([data])
        self.index.add(np.array(embedding))
        self.memories.append(data)
        return len(self.memories) - 1

    def retrieve(self, query, top_k=5):
        query_embedding = self.model.encode([query])
        distances, indices = self.index.search(np.array(query_embedding), top_k)
        return [self.memories[i] for i in indices[0] if i != -1]

# Demo usage
if __name__ == "__main__":
    memory = AgentMemory()
    memory.store("User asked about AI agents.")
    results = memory.retrieve("Tell me about agents.")
    print(results)
