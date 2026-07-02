import pandas as pd
from core.execution.paper_journal import load_trades


def get_portfolio_analytics() -> dict:
    df = load_trades()

    if df.empty:
        return {
            "Total Trades": 0,
            "Open Trades": 0,
            "Win Rate": 0,
            "Total PnL": 0,
            "Average Risk": 0,
            "Data": pd.DataFrame()
        }

    open_trades = len(df[df["Status"] == "OPEN"]) if "Status" in df.columns else len(df)

    total_pnl = df["PnL"].sum() if "PnL" in df.columns else 0

    if "PnL" in df.columns and len(df) > 0:
        win_rate = round((df[df["PnL"] > 0].shape[0] / len(df)) * 100, 2)
    else:
        win_rate = 0

    avg_risk = df["Max Risk ₹"].mean() if "Max Risk ₹" in df.columns else 0

    return {
        "Total Trades": len(df),
        "Open Trades": open_trades,
        "Win Rate": win_rate,
        "Total PnL": round(total_pnl, 2),
        "Average Risk": round(avg_risk, 2),
        "Data": df
    }