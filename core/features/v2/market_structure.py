import pandas as pd


def add_market_structure(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["HH"] = (df["High"] > df["High"].shift(1)).astype(int)
    df["HL"] = (df["Low"] > df["Low"].shift(1)).astype(int)

    df["LH"] = (df["High"] < df["High"].shift(1)).astype(int)
    df["LL"] = (df["Low"] < df["Low"].shift(1)).astype(int)

    df["BREAKOUT_HIGH"] = (
        df["Close"] > df["High"].rolling(20).max().shift(1)
    ).astype(int)

    df["BREAKOUT_LOW"] = (
        df["Close"] < df["Low"].rolling(20).min().shift(1)
    ).astype(int)

    return df