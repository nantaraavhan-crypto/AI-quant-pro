import pandas as pd
import ta


def add_volatility_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["ATR"] = ta.volatility.average_true_range(
        df["High"], df["Low"], df["Close"], window=14
    )

    df["BB_HIGH"] = ta.volatility.bollinger_hband(df["Close"], window=20)
    df["BB_LOW"] = ta.volatility.bollinger_lband(df["Close"], window=20)
    df["BB_WIDTH"] = ta.volatility.bollinger_wband(df["Close"], window=20)

    df["VOLATILITY_20D"] = df["Close"].pct_change().rolling(20).std()

    return df