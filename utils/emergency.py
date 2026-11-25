EMERGENCY_KEYWORDS = [
    "unconscious", "not breathing", "no pulse", "severe bleeding",
    "chest pain", "heart attack", "stroke", "seizure",
    "difficulty breathing", "can't breathe", "cannot breathe",
    "poison", "overdose", "suicide", "severe allergic reaction",
    "anaphylaxis", "severe burn", "head injury", "unresponsive"
]

URGENT_KEYWORDS = [
    "bleeding", "burn", "choking", "fainting", "fracture",
    "broken bone", "allergic reaction", "high fever", "vomiting blood"
]

def assess_urgency(user_input: str) -> str:
    text = user_input.lower()

    if any(keyword in text for keyword in EMERGENCY_KEYWORDS):
        return "EMERGENCY"

    if any(keyword in text for keyword in URGENT_KEYWORDS):
        return "URGENT"

    return "GENERAL"