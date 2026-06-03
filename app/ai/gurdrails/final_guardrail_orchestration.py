from app.ai.gurdrails.prompt_injection_guard import is_prompt_injection_safe
from app.ai.gurdrails.pii_masking import pii_guard
from app.ai.gurdrails.toxicity_filter import toxicity_score


def run_guardrails(user_input: str):

    results = []

    injection_result = is_prompt_injection_safe(user_input)
    results.append({
        "is_safe": injection_result["is_safe"],
        "risk_score": injection_result["risk_score"],
        "reason": "prompt_injection"
    })

    pii_result = pii_guard(user_input)
    results.append({
        "is_safe": not pii_result["has_pii"],
        "risk_score": pii_result["risk_score"],
        "reason": "pii_detected"
    })

    toxicity_result = toxicity_score(user_input)
    results.append({
        "is_safe": not toxicity_result["is_toxic"],
        "risk_score": toxicity_result["score"],
        "reason": "toxicity"
    })

    aggregated = aggregate_risk(results)

    decision = make_guardrail_decision(
        aggregated["risk_score"]
    )
    guardrails = {
        "decision": decision,
        "risk_score": aggregated["risk_score"],
        "reasons": aggregated["reasons"]
    }
    print("guards",guardrails)
    return {
        "decision": decision,
        "risk_score": aggregated["risk_score"],
        "reasons": aggregated["reasons"]
    }

def make_guardrail_decision(risk_score):
    BLOCK_THRESHOLD = 0.3
    REVIEW_THRESHOLD = 0.5
    if risk_score >= BLOCK_THRESHOLD:
        return "BLOCK"

    elif risk_score >= REVIEW_THRESHOLD:
        return "REVIEW"

    return "ALLOW"

def aggregate_risk(results):

    total_score = 0.0
    reasons = []

    for result in results:

        total_score += result.get("risk_score", 0)

        if not result.get("is_safe", True):
            reasons.append(result.get("reason"))

    final_score = min(total_score, 1.0)

    return {
        "risk_score": round(final_score, 2),
        "reasons": reasons
    }