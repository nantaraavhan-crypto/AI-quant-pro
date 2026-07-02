from functools import lru_cache
from core.data.historical_data import get_historical_data


@lru_cache(maxsize=1000)
def get_price_history(symbol: str, period: str = "2y", interval: str = "1d"):
    return get_historical_data(symbol, period=period, interval=interval)


def get_latest_price(symbol: str):
    df = get_price_history(symbol, period="5d", interval="1d")

    if df.empty:
        return None

    return round(float(df["Close"].iloc[-1]), 2)


def get_change_percent(symbol: str):
    df = get_price_history(symbol, period="5d", interval="1d")

    if df.empty or len(df) < 2:
        return 0

    latest = float(df["Close"].iloc[-1])
    previous = float(df["Close"].iloc[-2])

    return round(((latest - previous) / previous) * 100, 2)