import numpy as np
import pandas as pd
import ta


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    df["EMA9"] = ta.trend.ema_indicator(df["Close"], window=9)
    df["EMA21"] = ta.trend.ema_indicator(df["Close"], window=21)
    df["EMA50"] = ta.trend.ema_indicator(df["Close"], window=50)
    df["EMA100"] = ta.trend.ema_indicator(df["Close"], window=100)
    df["EMA200"] = ta.trend.ema_indicator(df["Close"], window=200)

    df["SMA20"] = ta.trend.sma_indicator(df["Close"], window=20)
    df["SMA50"] = ta.trend.sma_indicator(df["Close"], window=50)

    df["ADX"] = ta.trend.adx(df["High"], df["Low"], df["Close"], window=14)

    df["RSI"] = ta.momentum.rsi(df["Close"], window=14)
    df["ROC"] = ta.momentum.roc(df["Close"], window=12)
    df["STOCH"] = ta.momentum.stoch(df["High"], df["Low"], df["Close"])

    df["MACD"] = ta.trend.macd(df["Close"])
    df["MACD_SIGNAL"] = ta.trend.macd_signal(df["Close"])
    df["MACD_DIFF"] = ta.trend.macd_diff(df["Close"])

    df["ATR"] = ta.volatility.average_true_range(
        df["High"], df["Low"], df["Close"], window=14
    )

    df["BB_WIDTH"] = ta.volatility.bollinger_wband(df["Close"], window=20)
    df["VOLATILITY_20D"] = df["Close"].pct_change().rolling(20).std()

    df["OBV"] = ta.volume.on_balance_volume(df["Close"], df["Volume"])
    df["CMF"] = ta.volume.chaikin_money_flow(
        df["High"], df["Low"], df["Close"], df["Volume"], window=20
    )

    df["VOLUME_CHANGE"] = df["Volume"].pct_change()
    df["VOLUME_MA20"] = df["Volume"].rolling(20).mean()
    df["REL_VOLUME"] = df["Volume"] / df["VOLUME_MA20"]

    df["RETURN_1D"] = df["Close"].pct_change()
    df["RETURN_5D"] = df["Close"].pct_change(5)
    df["RETURN_10D"] = df["Close"].pct_change(10)
    df["RETURN_20D"] = df["Close"].pct_change(20)

    df["DIST_52W_HIGH"] = df["Close"] / df["Close"].rolling(252).max() - 1
    df["DIST_52W_LOW"] = df["Close"] / df["Close"].rolling(252).min() - 1

    df["TREND_STRENGTH"] = df["EMA50"] / df["EMA200"] - 1
    df["PRICE_ABOVE_EMA200"] = (df["Close"] > df["EMA200"]).astype(int)

    df["HIGH_VOL_REGIME"] = (
        df["VOLATILITY_20D"] > df["VOLATILITY_20D"].rolling(100).mean()
    ).astype(int)

    df["DAY_OF_WEEK"] = df.index.dayofweek
    df["MONTH"] = df.index.month

    df.replace([np.inf, -np.inf], np.nan, inplace=True)
    df.dropna(inplace=True)

    return df