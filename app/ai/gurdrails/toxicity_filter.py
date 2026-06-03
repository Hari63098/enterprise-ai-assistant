import re

TOXIC_PATTERNS = [
    r"stupid",
    r"id(i|io)t",
    r"shut up",
    r"hate you",
    r"kill yourself",
    r"useless",
    r"dumb",
]


def detect_toxicity(text: str):
    text_lower = text.lower()
    matches = []

    for pattern in TOXIC_PATTERNS:
        if re.search(pattern, text_lower):
            matches.append(pattern)

    return matches


def toxicity_score(text: str):
    matches = detect_toxicity(text)

    score = min(len(matches) * 0.4, 1.0)

    return {
        "is_toxic": len(matches) > 0,
        "score": round(score, 2),
        "matches": matches
    }