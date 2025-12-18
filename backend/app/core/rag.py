import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
import os
import pickle

# Global mock data
MOCK_PAST_PROPOSALS = [
    "We successfully delivered a CRM system for a FinTech client using React and Python...",
    "Our team built a high-frequency trading platform with low-latency requirements...",
    "Implemented an AI chatbot for customer support that reduced ticket volume by 40%...",
    "Cloud migration project for a healthcare provider, ensuring HIPAA compliance...",
    "Developed a SaaS platform for HR management with automated payroll features..."
]

class SimpleRAG:
    def __init__(self):
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.dimension = 384
        self.index = faiss.IndexFlatL2(self.dimension)
        self.documents = []
        
        # Seed with data
        self.add_documents(MOCK_PAST_PROPOSALS)

    def add_documents(self, docs: list[str]):
        if not docs:
            return
        embeddings = self.model.encode(docs)
        self.index.add(np.array(embeddings).astype('float32'))
        self.documents.extend(docs)

    def search(self, query: str, k: int = 2) -> list[str]:
        if not self.documents:
            return []
        
        query_vector = self.model.encode([query])
        D, I = self.index.search(np.array(query_vector).astype('float32'), k)
        
        results = []
        for idx in I[0]:
            if idx < len(self.documents) and idx >= 0:
                results.append(self.documents[idx])
        return results

# Singleton instance
rag_system = SimpleRAG()

def retrieve_context(query: str) -> list[str]:
    return rag_system.search(query)
