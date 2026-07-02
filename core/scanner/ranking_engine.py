def calculate_final_rank(row: dict) -> float:
    probability = float(row.get("ML Probability %", 0))
    ai_score = float(row.get("AI Score", 0))
    rr = float(row.get("Risk/Reward", 0))
    risk = float(row.get("Risk", 100))

    score = (
        probability * 0.45
        + ai_score * 0.35
        + min(rr * 10, 20)
        - risk * 0.10
    )

    return round(score, 2)


def get_trade_quality(score: float) -> str:
    if score >= 75:
        return "HIGH QUALITY"
    if score >= 60:
        return "GOOD"
    if score >= 45:
        return "WATCH"
    return "AVOID"