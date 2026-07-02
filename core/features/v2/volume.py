import pandas as pd
import ta


def add_volume_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["OBV"] = ta.volume.on_balance_volume(df["Close"], df["Volume"])

    df["CMF"] = ta.volume.chaikin_money_flow(
        df["High"], df["Low"], df["Close"], df["Volume"], window=20
    )

    df["MFI"] = ta.volume.money_flow_index(
        df["High"], df["Low"], df["Close"], df["Volume"], window=14
    )

    df["VOLUME_MA20"] = df["Volume"].rolling(20).mean()
    df["REL_VOLUME"] = df["Volume"] / df["VOLUME_MA20"]

    return df