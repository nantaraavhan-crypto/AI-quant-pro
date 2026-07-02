def create_trade_plan(price: float, atr: float, ai_score: float, confidence: float) -> dict:
    entry_low = price * 0.997
    entry_high = price * 1.003

    stop_loss = price - (1.5 * atr)
    target_1 = price + (2.0 * atr)
    target_2 = price + (3.0 * atr)

    risk = price - stop_loss
    reward = target_1 - price
    rr = reward / risk if risk > 0 else 0

    if ai_score >= 75 and confidence >= 65 and rr >= 1.2:
        recommendation = "BUY WATCH"
    elif ai_score >= 60:
        recommendation = "WAIT"
    else:
        recommendation = "AVOID"

    return {
        "Recommendation": recommendation,
        "Entry Low": round(entry_low, 2),
        "Entry High": round(entry_high, 2),
        "Stop Loss": round(stop_loss, 2),
        "Target 1": round(target_1, 2),
        "Target 2": round(target_2, 2),
        "Risk/Reward": round(rr, 2)
    }