def calculate_master_score(row: dict) -> dict:
    technical = float(row.get("AI Score", 0))
    ml_probability = float(row.get("ML Probability %", 0))
    rr = float(row.get("Risk/Reward", 0))
    risk = float(row.get("Risk", 100))

    fundamental = float(row.get("Fundamental Score", 50))
    news = float(row.get("News Score", 50))
    volume = float(row.get("Volume Score", 50))

    technical_score = min(technical, 100)
    probability_score = ml_probability
    risk_reward_score = min(rr * 20, 100)
    risk_control_score = max(0, 100 - risk)

    final_score = (
        technical_score * 0.25
        + probability_score * 0.25
        + fundamental * 0.15
        + volume * 0.15
        + news * 0.10
        + risk_reward_score * 0.05
        + risk_control_score * 0.05
    )

    if final_score >= 80:
        action = "STRONG BUY WATCH"
    elif final_score >= 65:
        action = "BUY WATCH"
    elif final_score >= 50:
        action = "HOLD / WAIT"
    else:
        action = "AVOID"

    return {
        "Master Score": round(final_score, 2),
        "Action": action,
        "Technical Score": round(technical_score, 2),
        "Probability Score": round(probability_score, 2),
        "Fundamental Score Used": round(fundamental, 2),
        "Volume Score Used": round(volume, 2),
        "News Score Used": round(news, 2),
        "Risk Reward Score": round(risk_reward_score, 2),
        "Risk Control Score": round(risk_control_score, 2),
    }