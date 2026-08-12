class DiseaseAdvisoryAgent:
    def advise(self, profile, message):
        text = (message + " " + profile.get("condition", "")).lower()
        if "diabetes" in text:
            return ["Choose fiber-rich foods", "Limit sugary drinks", "Monitor portions and follow your care plan."]
        if "blood pressure" in text or "hypertension" in text:
            return ["Prefer lower-sodium foods", "Choose vegetables, fruits and whole grains", "Follow clinical advice."]
        if "heart" in text:
            return ["Emphasize vegetables and whole grains", "Limit excess saturated fat and sodium."]
        return ["Maintain a varied, balanced diet and seek condition-specific professional advice when needed."]
