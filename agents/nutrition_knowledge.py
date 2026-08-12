from rag.knowledge_base import KnowledgeBase

class NutritionKnowledgeAgent:
    def __init__(self):
        self.kb = KnowledgeBase()

    def retrieve(self, query):
        return self.kb.search(query)
