import pandas as pd


def add_pattern_features(df: pd.DataFrame) -> pd.DataFrame:

    df = df.copy()

    body = abs(df["Close"] - df["Open"])
    candle = df["High"] - df["Low"]

    df["DOJI"] = (body < candle * 0.1).astype(int)

    lower_shadow = df[["Open", "Close"]].min(axis=1) - df["Low"]
    upper_shadow = df["High"] - df[["Open", "Close"]].max(axis=1)

    df["HAMMER"] = (
        (lower_shadow > body * 2) &
        (upper_shadow < body)
    ).astype(int)

    df["SHOOTING_STAR"] = (
        (upper_shadow > body * 2) &
        (lower_shadow < body)
    ).astype(int)

    prev_open = df["Open"].shift(1)
    prev_close = df["Close"].shift(1)

    df["BULL_ENGULF"] = (
        (prev_close < prev_open) &
        (df["Close"] > df["Open"]) &
        (df["Open"] < prev_close) &
        (df["Close"] > prev_open)
    ).astype(int)

    df["BEAR_ENGULF"] = (
        (prev_close > prev_open) &
        (df["Close"] < df["Open"]) &
        (df["Open"] > prev_close) &
        (df["Close"] < prev_open)
    ).astype(int)

    return df