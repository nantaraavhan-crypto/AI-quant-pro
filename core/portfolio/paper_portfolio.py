import pandas as pd
from core.execution.paper_journal import load_trades


def get_paper_portfolio():
    trades = load_trades()

    if trades.empty:
        return {
            "open_positions": pd.DataFrame(),
            "total_position_value": 0,
            "total_trades": 0,
            "open_trades": 0
        }

    open_positions = trades[trades["Status"] == "OPEN"].copy()

    total_position_value = (
        open_positions["Position Value"].sum()
        if not open_positions.empty
        else 0
    )

    return {
        "open_positions": open_positions,
        "total_position_value": round(total_position_value, 2),
        "total_trades": len(trades),
        "open_trades": len(open_positions)
    }