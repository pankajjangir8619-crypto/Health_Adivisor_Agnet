from config import Config

class LLMService:
    def generate(self, message, profile, context):
        # Demo mode works without IBM credentials.
        # Connect this adapter to your IBM watsonx.ai Granite endpoint when ready.
        name = profile.get("name") or "there"
        disease = context["disease"]
        preventive = context["preventive"]
        return (
            f"Hi {name}! Here is general guidance based on your request.\n\n"
            "Recommendations:\n" +
            "".join(f"• {x}\n" for x in disease[:3]) +
            "".join(f"• {x}\n" for x in preventive[:2]) +
            "\nPlease consult a qualified healthcare professional for diagnosis, treatment, medication changes, or urgent symptoms."
        )
