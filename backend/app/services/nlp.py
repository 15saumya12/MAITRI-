from typing import List


RELAXATION_TIPS = [
    "Take 5 deep breaths: inhale 4s, hold 4s, exhale 6s.",
    "10-minute stretching focusing on neck and shoulders.",
    "Guided imagery: visualize a calm Earth horizon for 2 minutes.",
]


def generate_response(message: str) -> str:
    text = message.lower().strip()
    if any(k in text for k in ["stress", "anxious", "panic"]):
        return (
            "I hear signs of stress. Let's slow breathing together. Would you like a 2-minute breathing exercise?"
        )
    if any(k in text for k in ["tired", "fatigue", "exhausted"]):
        return "Fatigue can build up in microgravity. Consider a short rest and hydration."
    return "I'm here with you. How are you feeling right now?"


def suggest_interventions(message: str) -> List[str]:
    suggestions = []
    text = message.lower()
    if "stress" in text or "anx" in text:
        suggestions.append("Box breathing 4-4-4-4 for 2 minutes")
        suggestions.append("Progressive muscle relaxation for 5 minutes")
    if "tired" in text or "fatigue" in text:
        suggestions.append("200ml water and light stretching")
        suggestions.append("Power nap: 15 minutes if schedule allows")
    return suggestions or RELAXATION_TIPS


