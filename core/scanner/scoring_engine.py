from dataclasses import dataclass


@dataclass
class AIScore:

    score: float

    confidence: float

    expected_return: float

    risk: float

    reasons: list


def calculate_ai_score(df):

    latest = df.iloc[-1]

    score = 0

    confidence = 50

    expected_return = 0

    risk = 50

    reasons = []

    # Trend

    if latest["EMA9"] > latest["EMA21"]:

        score += 15

        confidence += 5

        reasons.append("EMA9 above EMA21")

    if latest["EMA21"] > latest["EMA50"]:

        score += 15

        confidence += 5

        reasons.append("EMA21 above EMA50")

    if latest["EMA50"] > latest["EMA200"]:

        score += 15

        confidence += 5

        reasons.append("Long-term uptrend")

    # RSI

    if 50 <= latest["RSI"] <= 65:

        score += 10

        reasons.append("Healthy RSI")

    elif latest["RSI"] > 75:

        score -= 10

        reasons.append("Overbought")

    # ADX

    if latest["ADX"] > 25:

        score += 15

        confidence += 5

        reasons.append("Strong Trend")

    # MACD

    if latest["MACD"] > latest["MACD_SIGNAL"]:

        score += 10

        reasons.append("MACD Bullish")

    # Relative Volume

    if latest["REL_VOLUME"] > 1.5:

        score += 10

        confidence += 5

        reasons.append("High Relative Volume")

    # EMA200

    if latest["PRICE_ABOVE_EMA200"] == 1:

        score += 10

        reasons.append("Above EMA200")

    expected_return = round(score / 30, 2)

    risk = max(5, 100 - score)

    return AIScore(

        score=round(score, 2),

        confidence=min(confidence, 99),

        expected_return=expected_return,

        risk=risk,

        reasons=reasons

    )