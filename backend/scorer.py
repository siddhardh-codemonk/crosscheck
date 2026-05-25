def calculate_score(whois_result, vt_result, https_result, 
                    typosquat_result, urgency_result):
    score = 100
    reasons = []

    if whois_result["flagged"]:
        score -= 30
        reasons.append(whois_result["reason"])

    if vt_result["flagged"]:
        score -= 40
        reasons.append(vt_result["reason"])

    if https_result["flagged"]:
        score -= 15
        reasons.append(https_result["reason"])

    if typosquat_result["flagged"]:
        score -= 25
        reasons.append(typosquat_result["reason"])

    if urgency_result["flagged"]:
        score -= 20
        reasons.append(urgency_result["reason"])

    score = max(0, score)

    if score >= 70:
        verdict = "Safe"
    elif score >= 40:
        verdict = "Suspicious"
    else:
        verdict = "Phishing"

    return {"score": score, "verdict": verdict, "reasons": reasons}

def check_urgency(text: str):
    urgency_words = [
        "urgent", "suspended", "verify now", "act immediately",
        "winner", "click here", "limited time", "account locked",
        "unusual activity", "confirm your identity", "expires today"
    ]
    found = [w for w in urgency_words if w in text.lower()]
    if found:
        return {"flagged": True, 
                "reason": f"Urgency/manipulation language: {', '.join(found)}"}
    return {"flagged": False, "reason": ""}