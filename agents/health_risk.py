class HealthRiskAgent:
    def analyze(self, profile, message):
        text = (message + " " + profile.get("condition", "")).lower()
        risks = []
        if "blood pressure" in text or "hypertension" in text:
            risks.append("Consider lower-sodium food choices.")
        if "diabetes" in text:
            risks.append("Pay attention to carbohydrate quality and portions.")
        if "weight loss" in text or "obesity" in text:
            risks.append("Focus on sustainable portions and regular activity.")
        return risks or ["No specific risk identified from the information provided."]
