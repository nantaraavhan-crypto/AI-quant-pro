import pandas as pd
import ta


def add_trend_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["EMA9"] = ta.trend.ema_indicator(df["Close"], window=9)
    df["EMA21"] = ta.trend.ema_indicator(df["Close"], window=21)
    df["EMA50"] = ta.trend.ema_indicator(df["Close"], window=50)
    df["EMA200"] = ta.trend.ema_indicator(df["Close"], window=200)

    df["ADX"] = ta.trend.adx(df["High"], df["Low"], df["Close"], window=14)

    df["TREND_UP"] = (
        (df["EMA9"] > df["EMA21"]) &
        (df["EMA21"] > df["EMA50"]) &
        (df["EMA50"] > df["EMA200"])
    ).astype(int)

    df["PRICE_ABOVE_EMA200"] = (df["Close"] > df["EMA200"]).astype(int)

    return df