import yfinance as yf


def calculate_fundamental_score(symbol: str) -> dict:
    try:
        info = yf.Ticker(symbol).info

        score = 50
        reasons = []

        roe = info.get("returnOnEquity")
        debt_to_equity = info.get("debtToEquity")
        profit_margin = info.get("profitMargins")
        revenue_growth = info.get("revenueGrowth")
        earnings_growth = info.get("earningsGrowth")

        if roe and roe > 0.15:
            score += 15
            reasons.append("Strong ROE")

        if debt_to_equity is not None and debt_to_equity < 100:
            score += 10
            reasons.append("Manageable debt")

        if profit_margin and profit_margin > 0.10:
            score += 10
            reasons.append("Healthy profit margin")

        if revenue_growth and revenue_growth > 0.10:
            score += 10
            reasons.append("Revenue growth")

        if earnings_growth and earnings_growth > 0.10:
            score += 10
            reasons.append("Earnings growth")

        return {
            "Fundamental Score": min(round(score, 2), 100),
            "Fundamental Reasons": ", ".join(reasons) if reasons else "Limited fundamental data"
        }

    except Exception:
        return {
            "Fundamental Score": 50,
            "Fundamental Reasons": "Fundamental data unavailable"
        }