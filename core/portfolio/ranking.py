def rank_stocks(results: list[dict]) -> list[dict]:
    ranked = []

    for r in results:
        if "Error" in r:
            continue

        score = 0

        score += r["Return %"] * 2
        score += r["Profit Factor"] * 20
        score += r["Win Rate %"] * 0.3

        if r["Profit/Loss"] > 0:
            score += 10
        else:
            score -= 10

        if r["Profit Factor"] < 1:
            score -= 20

        if r["Trades"] < 10:
            score -= 10

        decision = "TRADE" if score >= 40 else "SKIP"

        ranked.append({
            **r,
            "Score": round(score, 2),
            "Decision": decision
        })

    return sorted(ranked, key=lambda x: x["Score"], reverse=True)