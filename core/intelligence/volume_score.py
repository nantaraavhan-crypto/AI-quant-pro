def calculate_volume_score(latest) -> dict:
    rel_volume = float(latest.get("REL_VOLUME", 1))
    cmf = float(latest.get("CMF", 0))
    mfi = float(latest.get("MFI", 50))

    score = 50
    reasons = []

    if rel_volume > 1.5:
        score += 25
        reasons.append("High relative volume")

    if cmf > 0:
        score += 10
        reasons.append("Positive money flow")

    if 50 < mfi < 80:
        score += 10
        reasons.append("Healthy MFI")

    if mfi >= 85:
        score -= 15
        reasons.append("Overbought volume condition")

    return {
        "Volume Score": max(0, min(round(score, 2), 100)),
        "Volume Reasons": ", ".join(reasons) if reasons else "Normal volume"
    }