import pandas as pd
import ta


def add_momentum_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["RSI"] = ta.momentum.rsi(df["Close"], window=14)
    df["ROC"] = ta.momentum.roc(df["Close"], window=12)

    df["MACD"] = ta.trend.macd(df["Close"])
    df["MACD_SIGNAL"] = ta.trend.macd_signal(df["Close"])
    df["MACD_DIFF"] = ta.trend.macd_diff(df["Close"])

    df["STOCH"] = ta.momentum.stoch(df["High"], df["Low"], df["Close"])

    return df