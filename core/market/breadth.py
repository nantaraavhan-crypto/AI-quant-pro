from core.data_provider.data_manager import get_change_percent


def calculate_market_breadth(symbols: list[str]) -> dict:
    gainers = 0
    losers = 0
    flat = 0

    changes = []

    for symbol in symbols:
        try:
            change = get_change_percent(symbol)
            changes.append({"Symbol": symbol, "Change %": change})

            if change > 0:
                gainers += 1
            elif change < 0:
                losers += 1
            else:
                flat += 1

        except Exception:
            continue

    total = gainers + losers + flat

    if total == 0:
        mood = "Unavailable"
    elif gainers / total >= 0.6:
        mood = "Bullish"
    elif losers / total >= 0.6:
        mood = "Bearish"
    else:
        mood = "Neutral"

    return {
        "Total": total,
        "Gainers": gainers,
        "Losers": losers,
        "Flat": flat,
        "Market Mood": mood,
        "Changes": changes
    }