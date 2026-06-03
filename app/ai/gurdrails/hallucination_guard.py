import re


def hallucination_signals(text: str):
    signals = []

    # Overconfident statements without evidence
    if "100%" in text or "guaranteed" in text:
        signals.append("overconfidence")

    # Fake policy / fake factual claims indicators
    fake_claims = [
        r"according to internal data",
        r"studies show",
        r"research proves",
    ]

    for pattern in fake_claims:
        if re.search(pattern, text.lower()):
            signals.append(pattern)

    return signals


def hallucination_score(text: str):

    signals = hallucination_signals(text)

    score = min(len(signals) * 0.5, 1.0)

    return {
        "risk_score": round(score, 2),
        "signals": signals,
        "is_risky": len(signals) > 0
    }