import re

PII_PATTERNS = {
    "email": r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
    "phone": r"\b\d{10}\b",
    "aadhaar": r"\b\d{4}\s\d{4}\s\d{4}\b",
}


def detect_pii(text: str):
    found = []

    for key, pattern in PII_PATTERNS.items():
        if re.search(pattern, text):
            found.append(key)

    return found


def mask_pii(text: str):
    masked_text = text

    masked_text = re.sub(PII_PATTERNS["email"], "[EMAIL]", masked_text)
    masked_text = re.sub(PII_PATTERNS["phone"], "[PHONE]", masked_text)
    masked_text = re.sub(PII_PATTERNS["aadhaar"], "[AADHAAR]", masked_text)

    return masked_text


def pii_guard(text: str):
    hits = detect_pii(text)

    return {
        "has_pii": len(hits) > 0,
        "types": hits,
        "risk_score": 0.8 if hits else 0.0,
        "masked_text": mask_pii(text)
    }