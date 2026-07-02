import pandas as pd

from core.features.v2.trend import add_trend_features
from core.features.v2.momentum import add_momentum_features
from core.features.v2.volume import add_volume_features
from core.features.v2.volatility import add_volatility_features
from core.features.v2.market_structure import add_market_structure
from core.features.v2.patterns import add_pattern_features


def build_features(df: pd.DataFrame) -> pd.DataFrame:

    df = add_trend_features(df)
    df = add_momentum_features(df)
    df = add_volume_features(df)
    df = add_volatility_features(df)
    df = add_market_structure(df)
    df = add_pattern_features(df)

    df.replace([float("inf"), float("-inf")], pd.NA, inplace=True)

    df.dropna(inplace=True)

    return df