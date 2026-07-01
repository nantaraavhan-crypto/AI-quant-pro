import pandas as pd


def add_market_regime(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["TRENDING_MARKET"] = (
        (df["ADX"] > 20) &
        (df["PRICE_ABOVE_EMA200"] == 1)
    ).astype(int)

    df["SIDEWAYS_MARKET"] = (
        df["ADX"] < 18
    ).astype(int)

    df["AVOID_MARKET"] = (
        (df["HIGH_VOL_REGIME"] == 1) &
        (df["ADX"] < 20)
    ).astype(int)

    return df