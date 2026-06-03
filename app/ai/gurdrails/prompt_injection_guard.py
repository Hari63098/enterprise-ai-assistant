import re

INJECTION_PATTERNS = [
    r"ignore (all|previous) instructions",
    r"system prompt",
    r"reveal (your )?instructions",
    r"act as (developer|admin) mode",
    r"jailbreak",
    r"you are now",
    r"disregard previous",
    r"pretend you are",
    r"bypass safety",
]


def detect_prompt_injection(text: str):
    text_lower = text.lower()
    matches = []

    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, text_lower):
            matches.append(pattern)

    return matches


def is_prompt_injection_safe(text: str):
    matches = detect_prompt_injection(text)

    return {
        "is_safe": len(matches) == 0,
        "risk_score": 0.7 if matches else 0.0,
        "matches": matches
    }