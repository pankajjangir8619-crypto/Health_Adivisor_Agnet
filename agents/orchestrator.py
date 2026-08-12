from agents.nutrition_knowledge import NutritionKnowledgeAgent
from agents.health_risk import HealthRiskAgent
from agents.disease_advisory import DiseaseAdvisoryAgent
from agents.preventive_health import PreventiveHealthAgent
from agents.food_feedback import FoodFeedbackAgent
from services.llm_service import LLMService

class HealthAdvisoryOrchestrator:
    def __init__(self):
        self.knowledge = NutritionKnowledgeAgent()
        self.risk = HealthRiskAgent()
        self.disease = DiseaseAdvisoryAgent()
        self.preventive = PreventiveHealthAgent()
        self.food = FoodFeedbackAgent()
        self.llm = LLMService()

    def run(self, message, profile):
        context = {
            "knowledge": self.knowledge.retrieve(message),
            "risk": self.risk.analyze(profile, message),
            "disease": self.disease.advise(profile, message),
            "preventive": self.preventive.advise(profile),
            "food": self.food.analyze(message)
        }
        return {
            "answer": self.llm.generate(message, profile, context),
            "agents": context,
            "safety": "General guidance only; not a substitute for professional medical advice."
        }
