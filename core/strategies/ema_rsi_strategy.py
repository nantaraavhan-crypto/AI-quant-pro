import pandas as pd


def generate_signals(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["Signal"] = 0

    buy = (
        (df["TRENDING_MARKET"] == 1) &
        (df["AVOID_MARKET"] == 0) &
        (df["EMA9"] > df["EMA21"]) &
        (df["RSI"] > 45) &
        (df["RSI"] < 70)
    )

    sell = (
        (df["EMA9"] < df["EMA21"]) |
        (df["RSI"] > 78) |
        (df["AVOID_MARKET"] == 1)
    )

    df.loc[buy, "Signal"] = 1
    df.loc[sell, "Signal"] = -1

    return df