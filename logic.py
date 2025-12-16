def detect_tone(text: str) -> str:
    t = text.strip()

    if t == "" or t == "…":
        return "HEAVY"

    if len(t) <= 3:
        return "DRY"

    if "!" in t or any(c*2 in t for c in "aeiou"):
        return "WARM"

    if any(word in t.lower() for word in ["tired", "idk", "meh", "empty", "..."]):
        return "HEAVY"

    if any(word in t.lower() for word in ["lol", "haha", "😂", "🙂"]):
        return "PLAYFUL"

    return "NEUTRAL"

def detect_intent(text: str) -> str:
    t = text.lower().strip()

    if t.startswith(("hi", "hey", "hello")):
        return "GREETING"

    # CHECKIN must come BEFORE QUESTION
    if t in [
        "how are you?",
        "how r u?",
        "how are you doing?",
        "how's it going?"
    ]:
        return "CHECKIN"

    if t.endswith("?"):
        return "QUESTION"

    if any(word in t for word in ["feel", "tired", "sad", "idk", "meh"]):
        return "VENT"

    return "STATEMENT"

def choose_response_type(intent: str) -> str:
    return {
        "GREETING": "ACKNOWLEDGE",
        "QUESTION": "ANSWER",
        "VENT": "STAY_WITH",
        "STATEMENT": "REFLECT"
    }.get(intent, "REFLECT")
