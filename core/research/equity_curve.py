def build_equity_curve(
    trades: list[dict],
    initial_capital: float
) -> tuple[list[dict], float]:
    equity = initial_capital
    peak = initial_capital
    max_drawdown = 0
    curve = []

    for trade in trades:
        if trade["Type"] == "SELL":
            equity += trade["Profit"]
            peak = max(peak, equity)

            drawdown = ((equity - peak) / peak) * 100
            max_drawdown = min(max_drawdown, drawdown)

            curve.append({
                "Date": trade["Date"],
                "Equity": round(equity, 2),
                "Drawdown %": round(drawdown, 2)
            })

    return curve, round(max_drawdown, 2)