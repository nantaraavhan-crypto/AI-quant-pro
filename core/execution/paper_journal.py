from pathlib import Path
from datetime import datetime
import pandas as pd


JOURNAL_PATH = Path("storage/paper_trades/paper_trades.csv")


def create_paper_trade(
    symbol: str,
    price: float,
    ai_score: float,
    confidence: float,
    risk: float,
    expected_return: float,
    reasons: str,
    capital: float = 100000,
    position_pct: float = 0.10
) -> dict:
    position_value = capital * position_pct
    quantity = int(position_value // price)

    stop_loss = round(price * 0.98, 2)
    target = round(price * 1.04, 2)

    trade = {
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Symbol": symbol,
        "Type": "BUY",
        "Entry Price": round(price, 2),
        "Quantity": quantity,
        "Position Value": round(quantity * price, 2),
        "Stop Loss": stop_loss,
        "Target": target,
        "AI Score": ai_score,
        "Confidence": confidence,
        "Risk": risk,
        "Expected Return %": expected_return,
        "Reasons": reasons,
        "Status": "OPEN"
    }

    save_trade(trade)
    return trade


def save_trade(trade: dict) -> None:
    JOURNAL_PATH.parent.mkdir(parents=True, exist_ok=True)

    df_new = pd.DataFrame([trade])

    if JOURNAL_PATH.exists():
        df_old = pd.read_csv(JOURNAL_PATH)
        df = pd.concat([df_old, df_new], ignore_index=True)
    else:
        df = df_new

    df.to_csv(JOURNAL_PATH, index=False)


def load_trades() -> pd.DataFrame:
    if JOURNAL_PATH.exists():
        return pd.read_csv(JOURNAL_PATH)

    return pd.DataFrame()