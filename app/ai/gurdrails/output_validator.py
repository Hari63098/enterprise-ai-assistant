import re


def contains_sensitive_output(text: str):
    patterns = [
        r"\b\d{16}\b",  # credit card
        r"[A-Z]{5}[0-9]{4}[A-Z]{1}",  # PAN India example
    ]

    for p in patterns:
        if re.search(p, text):
            return True

    return False


def output_validator(response_text: str):

    blocked = contains_sensitive_output(response_text)

    return {
        "is_valid": not blocked,
        "reason": "sensitive_data_detected" if blocked else "clean",
        "risk_score": 0.9 if blocked else 0.0
    }