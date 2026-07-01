def calculate_score(df):

    latest = df.iloc[-1]

    score = 0
    reasons = []

    if latest["EMA9"] > latest["EMA21"]:
        score += 15
        reasons.append("Short-term trend")

    if latest["EMA21"] > latest["EMA50"]:
        score += 15
        reasons.append("Medium-term trend")

    if latest["EMA50"] > latest["EMA200"]:
        score += 15
        reasons.append("Long-term trend")

    if 50 < latest["RSI"] < 70:
        score += 10
        reasons.append("Healthy RSI")

    if latest["ADX"] > 25:
        score += 15
        reasons.append("Strong trend")

    if latest["MACD"] > latest["MACD_SIGNAL"]:
        score += 10
        reasons.append("MACD bullish")

    if latest["REL_VOLUME"] > 1.5:
        score += 10
        reasons.append("High relative volume")

    if latest["PRICE_ABOVE_EMA200"] == 1:
        score += 10
        reasons.append("Above EMA200")

    return {
        "Score": score,
        "Reasons": reasons
    }