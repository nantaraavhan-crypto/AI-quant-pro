import yfinance as yf


POSITIVE_WORDS = [
    "profit", "growth", "surge", "rally", "upgrade", "beats",
    "expansion", "order", "contract", "record", "strong"
]

NEGATIVE_WORDS = [
    "loss", "fall", "drop", "downgrade", "misses", "fraud",
    "probe", "weak", "decline", "debt", "default"
]


def calculate_news_score(symbol: str) -> dict:
    try:
        news = yf.Ticker(symbol).news

        if not news:
            return {
                "News Score": 50,
                "News Sentiment": "Neutral",
                "News Headlines": "No recent news found"
            }

        headlines = []
        score = 50

        for item in news[:5]:
            title = item.get("title", "")
            headlines.append(title)

            text = title.lower()

            for word in POSITIVE_WORDS:
                if word in text:
                    score += 5

            for word in NEGATIVE_WORDS:
                if word in text:
                    score -= 5

        score = max(0, min(score, 100))

        if score >= 65:
            sentiment = "Positive"
        elif score <= 40:
            sentiment = "Negative"
        else:
            sentiment = "Neutral"

        return {
            "News Score": round(score, 2),
            "News Sentiment": sentiment,
            "News Headlines": " | ".join(headlines[:3])
        }

    except Exception:
        return {
            "News Score": 50,
            "News Sentiment": "Unavailable",
            "News Headlines": "News data unavailable"
        }