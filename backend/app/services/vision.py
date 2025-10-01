def detect_fatigue_from_image_bytes(image_bytes: bytes) -> dict:
    # Demo stub: simply return a random-ish but deterministic value
    score = (sum(image_bytes[:100]) % 100) / 100 if image_bytes else 0.1
    level = "low" if score < 0.33 else ("moderate" if score < 0.66 else "high")
    return {"fatigue_score": score, "level": level}


