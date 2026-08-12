class FoodFeedbackAgent:
    def analyze(self, message):
        text = message.lower()
        flags = []
        if "fried" in text: flags.append("Fried foods may be high in calories and saturated fat.")
        if "soda" in text or "soft drink" in text: flags.append("Sugary drinks can add substantial free sugar.")
        if "chips" in text: flags.append("Packaged snacks may be high in sodium.")
        return flags or ["No obvious food-related flag detected."]
