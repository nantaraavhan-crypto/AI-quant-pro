import pandas as pd

from core.data.historical_data import get_historical_data
from core.features.v2.feature_engine import build_features


def build_ml_dataset(
    symbols: list[str],
    horizon: int = 5,
    target_return: float = 0.02
) -> pd.DataFrame:
    all_data = []

    for symbol in symbols:
        try:
            df = get_historical_data(symbol)
            df = build_features(df)

            df["Future_Return"] = (df["Close"].shift(-horizon) - df["Close"]) / df["Close"]
            df["Target"] = (df["Future_Return"] > target_return).astype(int)
            df["Symbol"] = symbol

            df.dropna(inplace=True)
            all_data.append(df)

            print(f"Loaded {symbol}: {len(df)} rows")

        except Exception as e:
            print(f"Error loading {symbol}: {e}")

    if not all_data:
        return pd.DataFrame()

    return pd.concat(all_data, axis=0)