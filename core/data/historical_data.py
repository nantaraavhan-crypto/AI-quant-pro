import pandas as pd
import yfinance as yf


def get_historical_data(
    symbol: str,
    period: str = "2y",
    interval: str = "1d"
) -> pd.DataFrame:
    df = yf.download(
        symbol,
        period=period,
        interval=interval,
        auto_adjust=True,
        progress=False
    )

    if df.empty:
        return df

    if hasattr(df.columns, "nlevels") and df.columns.nlevels > 1:
        df.columns = df.columns.get_level_values(0)

    df.dropna(inplace=True)
    return df